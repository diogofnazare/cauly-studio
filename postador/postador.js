// Agente postador @garagemzerada · API oficial do Instagram (login do Instagram)
// Uso:  node postador.js testar | fila | rodar | postar <arquivo.mp4>
// Lê ..\GRADE.md, publica cada Reel no horário (vídeo + legenda + capa) e anota em log.json.
const fs = require('fs'), path = require('path');
const AQUI = __dirname;
const CFG = JSON.parse(fs.readFileSync(path.join(AQUI, 'config.json'), 'utf8'));
const PASTA = path.resolve(AQUI, process.env.PASTA_VIDEOS || CFG.pasta_videos || '..');
const API = 'https://graph.facebook.com/' + (CFG.versao || 'v23.0');
const IG_ID = CFG.ig_user_id;
const LOG = path.join(AQUI, 'log.json');
const ANO = CFG.ano || 2026;
const ANTECEDENCIA_MIN = 15; // sobe o vídeo 15 min antes e publica na hora

const token = () => (process.env.IG_TOKEN || CFG.token || fs.readFileSync(path.join(AQUI, 'token.txt'), 'utf8')).trim();
const log = () => fs.existsSync(LOG) ? JSON.parse(fs.readFileSync(LOG, 'utf8')) : {};
const salvaLog = (l) => fs.writeFileSync(LOG, JSON.stringify(l, null, 2));
const agora = () => new Date();
const hora = (d) => d.toLocaleString('pt-BR', { timeZone: 'America/Sao_Paulo' });
const diz = (...a) => console.log('[' + hora(agora()) + ']', ...a);

async function api(metodo, caminho, params = {}) {
  const url = new URL(API + caminho);
  const op = { method: metodo, headers: { Authorization: 'Bearer ' + token() } };
  if (metodo === 'GET') for (const [k, v] of Object.entries(params)) url.searchParams.set(k, v);
  else { op.headers['Content-Type'] = 'application/json'; op.body = JSON.stringify(params); }
  const r = await fetch(url, op); const j = await r.json();
  if (j.error) throw new Error(j.error.message + ' (código ' + j.error.code + ')');
  return j;
}

// ---------- grade ----------
function lerGrade() {
  const txt = fs.readFileSync(path.join(PASTA, 'GRADE.md'), 'utf8');
  const itens = []; let dia = null;
  const linhas = txt.split(/\r?\n/);
  for (let i = 0; i < linhas.length; i++) {
    const L = linhas[i];
    const d = L.match(/^## \S+ (\d{2})\/(\d{2})/);
    if (d) { dia = { d: +d[1], m: +d[2] }; continue; }
    const p = L.match(/^\*\*(\d{2}):(\d{2}) · ([^*]+)\*\*.*?arquivo (\S+\.mp4)(.*)$/);
    if (!p || !dia) continue;
    const [, hh, mm, titulo, arquivo, resto] = p;
    // 00:xx da grade cai no dia seguinte
    const extra = +hh < 6 ? 1 : 0;
    const quando = new Date(Date.UTC(ANO, dia.m - 1, dia.d + extra, +hh + 3, +mm)); // BRT = UTC-3
    let j = i + 1; while (j < linhas.length && !linhas[j].startsWith('```')) j++;
    let k = j + 1; const leg = []; while (k < linhas.length && !linhas[k].startsWith('```')) leg.push(linhas[k++]);
    const audio = (resto.match(/áudio: (.+)$/) || [])[1] || '';
    const story = (resto.match(/Story às (\d{2}:\d{2}) com link (\S+)/) || []);
    const precisaMusica = /^Vitrine/.test(titulo) && audio && !/som original/i.test(audio);
    itens.push({
      id: arquivo, titulo: titulo.trim(), quando: quando.toISOString(), arquivo,
      capa: arquivo.replace('.mp4', '-capa.jpg'), legenda: leg.join('\n').trim(),
      audio, precisaMusica, story: story[1] ? { hora: story[1], link: story[2] } : null,
    });
    i = k;
  }
  return itens.sort((a, b) => a.quando.localeCompare(b.quando));
}

function deveAutomatizar(it) {
  const liberado = (CFG.liberados || []).includes(it.arquivo);
  if (!liberado && CFG.publicar_a_partir_de && new Date(it.quando) < new Date(CFG.publicar_a_partir_de)) return false;
  if (it.precisaMusica && (CFG.vitrine_com_musica || 'manual') === 'manual') return false;
  return true;
}

// ---------- publicação ----------
async function criarContainer(it) {
  const igId = IG_ID;
  const params = { media_type: 'REELS', upload_type: 'resumable', caption: it.legenda, share_to_feed: true };
  if (CFG.capa_url_base) params.cover_url = CFG.capa_url_base.replace(/\/?$/, '/') + it.capa;
  else params.thumb_offset = (CFG.thumb_offset_por_arquivo || {})[it.arquivo] ?? CFG.thumb_offset_ms ?? 0;
  const c = await api('POST', '/' + igId + '/media', params);
  const arq = path.join(PASTA, it.arquivo); const bytes = fs.readFileSync(arq);
  const up = await fetch(c.uri || ('https://rupload.facebook.com/ig-api-upload/' + (CFG.versao || 'v23.0') + '/' + c.id), {
    method: 'POST', body: bytes,
    headers: { Authorization: 'OAuth ' + token(), offset: '0', file_size: String(bytes.length) },
  });
  const uj = await up.json(); if (!uj.success) throw new Error('upload falhou: ' + JSON.stringify(uj));
  return { igId, container: c.id };
}

async function esperarPronto(container) {
  for (let t = 0; t < 60; t++) {
    const s = await api('GET', '/' + container, { fields: 'status_code,status' });
    if (s.status_code === 'FINISHED') return;
    if (s.status_code === 'ERROR' || s.status_code === 'EXPIRED') throw new Error('Instagram recusou o vídeo: ' + s.status);
    await new Promise((r) => setTimeout(r, 10000));
  }
  throw new Error('vídeo não ficou pronto em 10 min');
}

async function publicar(igId, container) {
  const p = await api('POST', '/' + igId + '/media_publish', { creation_id: container });
  const m = await api('GET', '/' + p.id, { fields: 'permalink' });
  return { midia: p.id, link: m.permalink };
}

// ---------- comandos ----------
async function testar() {
  const me = await api('GET', '/' + IG_ID, { fields: 'username,media_count' });
  diz('Conta conectada: @' + me.username + ' (' + me.media_count + ' posts)');
  const lim = await api('GET', '/' + IG_ID + '/content_publishing_limit', { fields: 'quota_usage,config' });
  const q = lim.data && lim.data[0];
  diz('Cota de publicação via API nas últimas 24h: ' + (q ? q.quota_usage + ' de ' + q.config.quota_total : JSON.stringify(lim)));
  const g = lerGrade(); diz('Grade: ' + g.length + ' Reels, ' + g.filter(deveAutomatizar).length + ' automáticos.');
  for (const a of g) if (!fs.existsSync(path.join(PASTA, a.arquivo))) diz('FALTA o arquivo ' + a.arquivo);
}

function fila() {
  const l = log(); const g = lerGrade();
  for (const it of g) {
    const st = l[it.id]?.status || (deveAutomatizar(it) ? 'na fila' : (CFG.publicar_a_partir_de && new Date(it.quando) < new Date(CFG.publicar_a_partir_de) ? 'fora da aprovação' : 'MANUAL (precisa de música do Instagram)'));
    console.log(hora(new Date(it.quando)).slice(0, 17), '·', it.titulo.padEnd(28), '·', it.arquivo.padEnd(16), '·', st,
      it.story ? '· story ' + it.story.hora + ' (manual, com link)' : '');
  }
}

async function processar(it, l, forcar) {
  const reg = l[it.id] || (l[it.id] = { status: 'na fila' });
  const falta = new Date(it.quando) - agora();
  if (reg.status === 'na fila' && (forcar || falta <= ANTECEDENCIA_MIN * 60000)) {
    diz('Subindo ' + it.arquivo + ' (' + it.titulo + ')');
    let c, ult;
    for (let t = 1; t <= 3 && !c; t++) {
      try { c = await criarContainer(it); } catch (e) { ult = e; diz('Tentativa ' + t + ' falhou: ' + e.message); await new Promise((r) => setTimeout(r, 20000)); }
    }
    if (!c) throw ult;
    Object.assign(reg, c, { status: 'enviado' }); salvaLog(l);
    await esperarPronto(reg.container); reg.status = 'pronto'; salvaLog(l);
    diz('Pronto para publicar às ' + hora(new Date(it.quando)));
  }
  if (reg.status === 'pronto' && (forcar || falta <= 0)) {
    Object.assign(reg, await publicar(reg.igId, reg.container), { status: 'publicado', em: agora().toISOString() }); salvaLog(l);
    diz('PUBLICADO ' + it.arquivo + ' → ' + reg.link);
  }
}

async function rodar() {
  diz('Agente postador ligado. Deixe esta janela aberta e o PC sem hibernar.');
  for (;;) {
    const l = log();
    const pend = lerGrade().filter(deveAutomatizar).filter((it) => l[it.id]?.status !== 'publicado' && !l[it.id]?.erro);
    if (!pend.length) { diz('Nada mais na fila. Encerrando.'); return; }
    for (const it of pend) {
      // não publica nada com mais de 2h de atraso (PC desligado etc.): marca para você decidir
      if (agora() - new Date(it.quando) > 2 * 3600000 && (l[it.id]?.status || 'na fila') === 'na fila') {
        (l[it.id] = l[it.id] || {}).erro = 'horário passou com o PC desligado'; salvaLog(l); diz('PULEI ' + it.arquivo + ': horário já passou'); continue;
      }
      try { await processar(it, l, false); }
      catch (e) { (l[it.id] = l[it.id] || {}).erro = e.message; salvaLog(l); diz('ERRO em ' + it.arquivo + ': ' + e.message); }
    }
    await new Promise((r) => setTimeout(r, 60000));
  }
}

async function postarAgora(arquivo) {
  const it = lerGrade().find((x) => x.arquivo === arquivo);
  if (!it) throw new Error(arquivo + ' não está na GRADE.md');
  const l = log(); delete (l[it.id] || {}).erro; await processar(it, l, true);
}

// Uma passada (GitHub Actions a cada 10 min): pega o que vence nos próximos 12 min, sobe, espera o horário e publica.
async function ciclo() {
  const l = log();
  try {
    const me = await api('GET', '/' + IG_ID, { fields: 'username,media_count' });
    const lim = await api('GET', '/' + IG_ID + '/content_publishing_limit', { fields: 'quota_usage' });
    l._ultima_execucao = { em: agora().toISOString(), conta: '@' + me.username, posts: me.media_count, cota_usada: lim.data?.[0]?.quota_usage, ok: true };
  } catch (e) { l._ultima_execucao = { em: agora().toISOString(), ok: false, erro: e.message }; }
  salvaLog(l); diz('Checagem: ' + JSON.stringify(l._ultima_execucao));
  const pend = lerGrade().filter(deveAutomatizar).filter((it) => l[it.id]?.status !== 'publicado' && !l[it.id]?.erro);
  for (const it of pend) {
    const falta = new Date(it.quando) - agora();
    if (falta < -2 * 3600000) { (l[it.id] = l[it.id] || {}).erro = 'horário passou há mais de 2h'; salvaLog(l); diz('PULEI ' + it.arquivo); continue; }
    if (falta > 12 * 60000) continue;
    try {
      await processar(it, l, false);
      const resta = new Date(it.quando) - agora();
      if (resta > 0) { diz('Aguardando ' + Math.round(resta / 1000) + ' s até ' + hora(new Date(it.quando))); await new Promise((r) => setTimeout(r, resta)); }
      await processar(it, l, false);
    } catch (e) { (l[it.id] = l[it.id] || {}).erro = e.message; salvaLog(l); diz('ERRO em ' + it.arquivo + ': ' + e.message); }
  }
  diz('Ciclo concluído.');
}

const [cmd, arg] = process.argv.slice(2);
Promise.resolve().then(() => ({ testar, fila, rodar, ciclo, postar: () => postarAgora(arg) }[cmd] || (() => console.log('Uso: node postador.js testar | fila | rodar | postar <arquivo.mp4>')))())
  .catch((e) => { diz('ERRO: ' + e.message); process.exit(1); });
