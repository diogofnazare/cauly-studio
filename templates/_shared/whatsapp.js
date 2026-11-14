/* Réplica fiel do WhatsApp (Android, tema claro) dentro de um celular realista, para vídeos e posts animados.
   Tudo é função pura de t (seek): nada de timer, Date ou Math.random. Guia de uso: docs/whatsapp-replica.md
   Requer engine/runtime.js (Cauly), brand/tokens.css (--wa-*) e templates/_shared/whatsapp.css.

   const ph = WA.phone(parent, { x, y, w, tela: "chat" | "lista" | "bloqueio", ... });  // ph.el, ph.update(t)

   Comuns:   hora: "10:42" | false (esconde a hora da barra de status) · bateria: 0–100
   chat:     contato: { nome, status: "online", foto: "caminho.jpg" }, data: "Hoje", msgs: [...], digitando: [t0, t1], busca: { t0, t1, alvo }
   lista:    conversas: [{ nome, foto, prev, ic: "foto" | "audio" | "doc", hora, n, at }]   (at ausente = já estava lá, na ordem dada)
             toque: [t, índice] destaca a conversa tocada
   story:    story: { nome, foto, src, tempo: "2 min", texto, ty, tat, t0, dur, n, idx }  (story de rede social, sem logo; barra idx enche em [t0, t0+dur])
   agenda:   dia: { sem: "QUA", n: "24", mes: "Dezembro" }, horas: [8, 18], eventos: [{ h: 9, dur: 1, t, s, cor: 1|2, at }], agora: 13.5,
             vazio: { h, dur, at, txt, s } (contorno tracejado piscando onde deveria haver um compromisso, com texto opcional)
   bloqueio: relogio: "10:42" | false, dia: "terça-feira, 28 de outubro", notifs: [{ nome, txt, at, app }]
   Mensagem: { at, me, h, de, cor (grupo: nome e cor 1–4 de quem mandou), k: "txt" | "img" | "aud" | "doc" | "stk" | "data", txt, hl, lido }
     img: src "caminho.jpg" (foto real ou gerada) ou pic "rotulo" | "pizza" | "prato" (desenhada) + txt (legenda opcional) · stk: pic "nervoso"
     aud: dur "4:02", play [t0, t1], vel "2x", trx { at, txt } (transcrição) · doc: nome, info */
(() => {
  const { prog, ease, lerp, clamp, set, spring } = Cauly;
  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
  const q = (r, s) => r.querySelector(s), qa = (r, s) => [...r.querySelectorAll(s)];
  const svg = (w, h, body, vb) => `<svg width="${w}" height="${h}" viewBox="${vb || `0 0 ${w} ${h}`}" fill="none">${body}</svg>`;
  const I = {
    back: svg(24, 24, '<path d="M20 11H7.8l5.6-5.6L12 4l-8 8 8 8 1.4-1.4L7.8 13H20z" fill="currentColor"/>'),
    video: svg(24, 24, '<rect x="2.5" y="6" width="13" height="12" rx="2.5" stroke="currentColor" stroke-width="2"/><path d="M16 10.5l5-3v9l-5-3z" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>'),
    call: svg(24, 24, '<path d="M6.6 3.5l2.6.4 1.3 4-2 1.6a12 12 0 006 6l1.6-2 4 1.3.4 2.6c.1.9-.6 1.7-1.5 1.7C10.6 19.1 4.9 13.4 4.9 5c0-.9.8-1.6 1.7-1.5z" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>'),
    dots: svg(24, 24, '<circle cx="12" cy="5" r="2" fill="currentColor"/><circle cx="12" cy="12" r="2" fill="currentColor"/><circle cx="12" cy="19" r="2" fill="currentColor"/>'),
    emoji: svg(24, 24, '<circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.8"/><circle cx="9" cy="10" r="1.3" fill="currentColor"/><circle cx="15" cy="10" r="1.3" fill="currentColor"/><path d="M8 14c1 1.6 2.4 2.4 4 2.4s3-.8 4-2.4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'),
    clip: svg(24, 24, '<path d="M16.5 7.5l-7.6 7.6a1.8 1.8 0 002.6 2.6l7.8-7.8a3.6 3.6 0 00-5.1-5.1l-8 8a5.4 5.4 0 007.6 7.6l6.8-6.8" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'),
    cam: svg(24, 24, '<path d="M4 7.5h3.5L9 5h6l1.5 2.5H20a1 1 0 011 1V18a1 1 0 01-1 1H4a1 1 0 01-1-1V8.5a1 1 0 011-1z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><circle cx="12" cy="13" r="3.5" stroke="currentColor" stroke-width="1.8"/>'),
    mic: svg(24, 24, '<rect x="9" y="3" width="6" height="11" rx="3" fill="currentColor"/><path d="M6 11a6 6 0 0012 0M12 17v4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'),
    play: svg(22, 22, '<path d="M6 3.5l13 7.5-13 7.5z" fill="currentColor"/>'),
    pause: svg(22, 22, '<rect x="5" y="3.5" width="4" height="15" rx="1" fill="currentColor"/><rect x="13" y="3.5" width="4" height="15" rx="1" fill="currentColor"/>'),
    tick2: svg(18, 12, '<path d="M1 6.5l3.2 3.2L10.4 2.5M7.6 9.7l.9.9 7-8.1" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'),
    search: svg(22, 22, '<circle cx="9.5" cy="9.5" r="6.5" stroke="currentColor" stroke-width="2"/><path d="M14.5 14.5L20 20" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'),
    photo: svg(16, 16, '<path d="M2.5 5h2.5l1-1.6h4L11 5h2.5v8h-11z" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/><circle cx="8" cy="9" r="2.2" stroke="currentColor" stroke-width="1.4"/>'),
    micS: svg(16, 16, '<rect x="6" y="2" width="4" height="7.5" rx="2" fill="currentColor"/><path d="M4 8a4 4 0 008 0M8 12v2.5" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/>'),
    docS: svg(16, 16, '<path d="M4 2h5.5L12.5 5v9h-8.5z" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/>'),
    chat: svg(20, 20, '<path d="M10 3a7 7 0 00-6 10.6L3 17l3.5-1A7 7 0 1010 3z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'),
    sig: svg(18, 14, '<rect x="1" y="9" width="3" height="4" rx=".6" fill="currentColor"/><rect x="5.5" y="6.5" width="3" height="6.5" rx=".6" fill="currentColor"/><rect x="10" y="4" width="3" height="9" rx=".6" fill="currentColor"/><rect x="14.5" y="1" width="3" height="12" rx=".6" fill="currentColor"/>'),
    wifi: svg(18, 14, '<path d="M9 13l2.4-3a3.9 3.9 0 00-4.8 0zM3.2 6.8a9 9 0 0111.6 0l-1.6 2a6.4 6.4 0 00-8.4 0zM.5 3.6a13 13 0 0117 0l-1.6 2a10.4 10.4 0 00-13.8 0z" fill="currentColor"/>'),
  };
  const bat = (p) => svg(26, 13, `<rect x=".75" y=".75" width="22" height="11.5" rx="3" stroke="currentColor" stroke-width="1.5" opacity=".5"/><rect x="2.5" y="2.5" width="${(18.5 * p / 100).toFixed(1)}" height="8" rx="1.5" fill="currentColor"/><rect x="24" y="4.2" width="1.6" height="4.6" rx=".8" fill="currentColor" opacity=".5"/>`);
  const img = (src) => `<img src="${src}" style="width:100%;height:100%;object-fit:cover;display:block">`;
  const avatar = (foto) => foto ? `<div class="wa-av">${img(foto)}</div>` : `<div class="wa-av">${svg(40, 40, '<circle cx="20" cy="15.5" r="7.2" style="fill:var(--paper)"/><path d="M5.5 37c1.6-8 7.4-12 14.5-12s12.9 4 14.5 12z" style="fill:var(--paper)"/>')}</div>`;
  // papel de parede com rabiscos (padrão fixo, sem aleatório)
  const doodles = () => { let b = ""; const S = 'style="stroke:var(--wa-doodle)" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"';
    for (let y = 0; y < 8; y++) for (let x = 0; x < 5; x++) { const cx = 40 + x * 88 + (y % 2) * 44, cy = 40 + y * 104, k = (x * 3 + y * 5) % 6;
      b += k === 0 ? `<circle cx="${cx}" cy="${cy}" r="11" ${S}/>` : k === 1 ? `<path d="M${cx - 10} ${cy - 2}c0-8 10-8 10 0 0-8 10-8 10 0 0 7-10 12-10 14-0-2-10-7-10-14z" ${S}/>`
        : k === 2 ? `<path d="M${cx} ${cy - 12}l3 8 9 .5-7 5.5 2.6 8.6-7.6-5-7.6 5 2.6-8.6-7-5.5 9-.5z" ${S}/>` : k === 3 ? `<path d="M${cx - 12} ${cy + 8}c4-14 20-18 24-18-2 10-8 22-24 18z" ${S}/>`
        : k === 4 ? `<rect x="${cx - 10}" y="${cy - 8}" width="20" height="16" rx="4" ${S}/>` : `<path d="M${cx - 12} ${cy}h24M${cx} ${cy - 12}v24" ${S}/>`; }
    return `<svg viewBox="0 0 412 820" preserveAspectRatio="xMidYMin slice">${b}</svg>`; };
  // fotos desenhadas (nada de foto de terceiros)
  const PIC = {
    // prateleira de farmácia com potes de suplemento genéricos (sem marca), o do meio em foco (31/10/2026)
    pote: () => { const jar = (x, w, h, c, lb, op = 1) => `<div style="position:absolute;left:${x}px;bottom:62px;width:${w}px;height:${h}px;opacity:${op}"><div style="position:absolute;left:8%;right:8%;top:0;height:16%;border-radius:6px 6px 2px 2px;background:rgba(40,40,40,1)"></div><div style="position:absolute;left:0;right:0;top:14%;bottom:0;border-radius:10px;background:${c};box-shadow:inset -8px 0 14px rgba(0,0,0,.18)"></div><div style="position:absolute;left:6%;right:6%;top:36%;height:40%;border-radius:4px;background:rgba(250,248,242,1);display:flex;flex-direction:column;align-items:center;justify-content:center;font:800 ${Math.round(w / 6.4)}px Inter UI,sans-serif;letter-spacing:.04em;color:rgba(30,30,30,1)">${lb}<i style="display:block;width:60%;height:4px;margin-top:5px;border-radius:2px;background:rgba(0,0,0,.18)"></i></div></div>`;
      return `<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(236,233,226,1),rgba(214,210,200,1))"></div>
      <div style="position:absolute;left:0;right:0;bottom:44px;height:18px;background:rgba(180,174,162,1)"></div><div style="position:absolute;left:0;right:0;bottom:0;height:44px;background:rgba(150,144,132,1)"></div>
      ${jar(-30, 96, 150, "rgba(96,120,150,1)", "WHEY", .9)}${jar(196, 96, 150, "rgba(170,90,70,1)", "BCAA", .9)}${jar(66, 132, 196, "rgba(46,46,46,1)", "CREATINA")}
      <div style="position:absolute;left:88px;bottom:48px;width:86px;height:16px;border-radius:3px;background:rgba(232,201,90,1)"></div>
      <div style="position:absolute;left:0;right:0;top:0;height:60px;background:linear-gradient(rgba(0,0,0,.18),transparent)"></div>`; },
    rotulo: () => `<div style="position:absolute;inset:0;background:linear-gradient(160deg,rgba(120,112,98,1),rgba(64,60,54,1))"></div>
      <div style="position:absolute;left:0;right:0;top:40px;height:10px;background:rgba(0,0,0,.25)"></div><div style="position:absolute;left:0;right:0;top:250px;height:10px;background:rgba(0,0,0,.25)"></div>
      <div style="position:absolute;left:30px;top:22px;width:212px;height:262px;transform:rotate(-5deg);background:var(--paper);border-radius:4px;box-shadow:0 10px 24px rgba(0,0,0,.45);padding:12px 12px;font:600 10.5px/1.25 var(--wa-font);color:var(--ink)">
        <div style="border:2px solid var(--ink);padding:7px 8px"><div style="font:800 13px/1.1 var(--wa-font)">INFORMAÇÃO<br>NUTRICIONAL</div><div style="font:500 9.5px var(--wa-font);margin:3px 0 4px">Porções por embalagem: 6 · Porção: 30 g</div>
        ${[["Valor energético (kcal)", "142"], ["Carboidratos (g)", "18"], ["Açúcares totais (g)", "11"], ["Açúcares adicionados (g)", "9"], ["Proteínas (g)", "2,1"], ["Gorduras totais (g)", "6,8"], ["Fibras (g)", "1,2"], ["Sódio (mg)", "210"]]
          .map(([a, b], i) => `<div style="display:flex;justify-content:space-between;border-top:${i ? 1 : 3}px solid var(--ink);padding:2.5px 0"><span>${a}</span><span>${b}</span></div>`).join("")}</div></div>
      <div style="position:absolute;inset:0;background:radial-gradient(120% 80% at 70% 10%,rgba(255,255,255,.18),transparent 60%)"></div>`,
    pizza: () => `<div style="position:absolute;inset:0;background:linear-gradient(150deg,rgba(150,104,70,1),rgba(98,64,40,1))"></div>
      <div style="position:absolute;left:31px;top:50px;width:200px;height:200px;border-radius:50%;background:var(--paper);box-shadow:0 12px 24px rgba(0,0,0,.35)"></div>
      <div style="position:absolute;left:61px;top:80px;width:140px;height:140px;border-radius:50%;background:conic-gradient(from 200deg,rgba(232,180,90,1) 0 70deg,transparent 70deg)"></div>
      ${[[110, 112], [128, 138], [100, 146]].map(([x, y]) => `<div style="position:absolute;left:${x}px;top:${y}px;width:20px;height:20px;border-radius:50%;background:rgba(176,52,40,1)"></div>`).join("")}`,
    prato: () => `<div style="position:absolute;inset:0;background:linear-gradient(150deg,rgba(150,104,70,1),rgba(98,64,40,1))"></div>
      <div style="position:absolute;left:31px;top:50px;width:200px;height:200px;border-radius:50%;background:var(--paper);box-shadow:0 12px 24px rgba(0,0,0,.35)"></div>
      <div style="position:absolute;left:66px;top:86px;width:70px;height:60px;border-radius:40%;background:rgba(240,236,226,1)"></div><div style="position:absolute;left:126px;top:84px;width:70px;height:56px;border-radius:45%;background:rgba(120,72,40,1)"></div>
      <div style="position:absolute;left:84px;top:146px;width:96px;height:62px;border-radius:40%;background:rgba(96,140,70,1)"></div>`,
  };
  const STK = { nervoso: () => svg(150, 150, '<circle cx="75" cy="78" r="62" style="fill:var(--paper)"/><circle cx="75" cy="78" r="54" style="fill:var(--wa-sticker)"/><ellipse cx="55" cy="70" rx="7" ry="10" style="fill:var(--ink)"/><ellipse cx="95" cy="70" rx="7" ry="10" style="fill:var(--ink)"/><path d="M55 104c12-8 28-8 40 0" stroke-width="6" stroke-linecap="round" style="stroke:var(--ink)"/><path d="M118 40c6 10 8 16 4 21s-12 2-11-5 4-10 7-16z" style="fill:var(--wa-unheard)"/>') };
  const meta = (m) => `<span class="mt">${m.h || ""}${m.me ? `<span style="color:${m.lido === false ? "var(--wa-meta)" : "var(--wa-tick)"};display:flex">${I.tick2}</span>` : ""}</span>`;

  function bubble(m) {
    const k = m.k || "txt";
    if (k === "data") return el("div", "wa-m ce", `<div class="wa-chip">${m.txt}</div>`);
    if (k === "stk") return el("div", "wa-m" + (m.me ? " me" : ""), `<div class="wa-stk">${(STK[m.pic] || STK.nervoso)()}${meta(m)}</div>`);
    let inner;
    if (k === "img") inner = `<div class="wa-b wa-im"><div class="ph">${m.src ? img(m.src) : (PIC[m.pic] || PIC.prato)()}${m.txt ? "" : `<div class="wa-ov">${m.h || ""}</div>`}</div>${m.txt ? `<div class="cap"><span class="tx">${m.txt}</span>${meta(m)}</div>` : ""}</div>`;
    else if (k === "aud") { const N = 34;
      inner = `<div class="wa-b wa-au"><div class="wa-aud"><div class="av">${avatar(m.foto)}<span class="mic" style="color:var(--wa-unheard)">${I.micS}</span></div><div class="sp" style="display:none"><span>${m.vel || "2x"}</span></div>
        <div class="wa-pl" style="color:var(--wa-icon)">${I.play}</div><div class="wv">${Array.from({ length: N }, (_, j) => `<i style="height:${(5 + Math.round(Math.abs(Math.sin(j * 1.37 + 0.4) * Math.cos(j * .53)) * 24))}px"></i>`).join("")}<span class="wa-dot" style="left:0"></span></div></div>
        <div class="wa-aud-ft"><span class="cur">${m.dur || "0:42"}</span>${meta(m)}</div>${m.trx ? `<div class="wa-trx"><div><small>Transcrição</small>${m.trx.txt}</div></div>` : ""}</div>`; }
    else if (k === "doc") inner = `<div class="wa-b wa-do"><div class="wa-doc"><div class="fi">${svg(30, 38, '<path d="M2 1h18l9 9v26a1 1 0 01-1 1H2a1 1 0 01-1-1V2a1 1 0 011-1z" style="fill:var(--paper);stroke:var(--wa-line)" stroke-width="1.5"/><path d="M20 1v9h9" style="stroke:var(--wa-line)" stroke-width="1.5"/><rect x="0" y="20" width="22" height="11" rx="2" style="fill:var(--wa-pdf)"/><text x="11" y="28.5" text-anchor="middle" font-family="Inter UI" font-weight="800" font-size="7.5" style="fill:var(--paper)">PDF</text>')}</div><div style="min-width:0"><b>${m.nome || "exame.pdf"}</b><small>${m.info || "2 páginas • PDF • 182 kB"}</small></div></div>${meta(m)}</div>`;
    else inner = `<div class="wa-b"><span class="tx">${m.txt}</span>${meta(m)}</div>`;
    // grupo: nome de quem mandou, colorido, em cima do conteúdo
    if (m.de && !m.me) inner = inner.replace(/^<div class="wa-b([^"]*)">/, `<div class="wa-b$1"><b class="wa-de" style="color:var(--wa-grp-${m.cor || 1})">${m.de}</b>`);
    const d = el("div", "wa-m" + (m.me ? " me" : ""), inner);
    q(d, ".wa-b, .wa-stk").appendChild(el("div", "wa-hl"));
    return d;
  }

  function phone(parent, o) {
    const W = o.w || 700, B = Math.round(W * .021), K = (W - 2 * B) / 412, H = Math.round(892 * K + 2 * B);
    const P = el("div", "wa-phone"); P.dataset.ui = "1"; // interface do celular: área segura só confere base e botões
    set(P, { left: (o.x ?? (1080 - W) / 2) + "px", top: (o.y ?? 160) + "px", width: W + "px", height: H + "px" });
    P.appendChild(el("div", "wa-btn")); set(P.lastChild, { top: H * .2 + "px", height: H * .09 + "px" });
    P.appendChild(el("div", "wa-btn")); set(P.lastChild, { top: H * .32 + "px", height: H * .05 + "px" });
    const G = el("div", "wa-glass"); set(G, { left: B + "px", top: B + "px", width: W - 2 * B + "px", height: H - 2 * B + "px" }); P.appendChild(G);
    const S = el("div", "wa-scr"); set(S, { transform: `scale(${K})` }); G.appendChild(S);
    const tela = o.tela || "chat", lock = tela === "bloqueio", dark = lock || tela === "story";
    const sb = el("div", "wa-sb" + (dark ? " sb2" : ""), `<span>${o.hora === false ? "" : o.hora || "10:42"}</span><span class="ic">${I.sig}${I.wifi}${bat(o.bateria ?? 78)}</span>`); S.appendChild(sb); sb.dataset.safe = "livre"; // barra de status: decorativa, pode ficar sob a interface do Reels
    S.appendChild(el("div", "wa-cam"));
    const nav = el("div", "wa-nav", "<i></i>"); S.appendChild(nav); if (dark) set(nav, { background: "transparent" }), set(q(nav, "i"), { background: "var(--paper)" });
    const api = { el: P, k: K, h: H, update: () => {} };
    parent.appendChild(P);

    if (tela === "chat") {
      const c = o.contato || {};
      S.appendChild(el("div", "wa-wall", doodles()));
      const hd = el("div", "wa-hd", `<span class="bk">${I.back}</span>${avatar(c.foto)}<div class="nm"><b>${c.nome || "Paciente"}</b><small>${c.status ?? "online"}</small></div><div class="ac">${I.video}${I.call}${I.dots}</div>`); S.appendChild(hd);
      const st = q(hd, "small");
      const box = el("div", "wa-msgs"); S.appendChild(box);
      S.appendChild(el("div", "wa-in", `<div class="fld" style="color:var(--wa-icon)">${I.emoji}<span style="color:var(--wa-meta)">Mensagem</span><span class="r">${I.clip}${I.cam}</span></div><div class="mic" style="color:var(--paper)">${I.mic}</div>`)); S.lastChild.dataset.safe = "livre";
      const list = [...(o.data ? [{ k: "data", txt: o.data, at: -1e9 }] : []), ...(o.msgs || []).map((m) => (m.k === "aud" && !m.me && !m.foto ? { ...m, foto: c.foto } : m))];
      const M = list.map((m, i) => { const d = bubble(m); box.appendChild(d); const pr = list[i - 1], first = !pr || pr.k === "data" || !!pr.me !== !!m.me || m.k === "data";
        if (first && m.k !== "data" && m.k !== "stk") d.classList.add("tail");
        return { ...m, el: d, gap: i === 0 ? 0 : first ? 10 : 3, at: m.at ?? -1e9,
          aud: m.k === "aud" ? { bars: qa(d, ".wv i"), dot: q(d, ".wa-dot"), cur: q(d, ".cur"), pl: q(d, ".wa-pl"), av: q(d, ".av"), sp: q(d, ".sp"), mic: q(d, ".mic"), trx: q(d, ".wa-trx") } : null, hl: m.hl, hlEl: q(d, ".wa-hl") }; });
      const HM = 892 - 94 - 82;
      api.update = (t) => {
        if (st) { const ty = o.digitando && t >= o.digitando[0] && t < o.digitando[1]; const tx = ty ? "digitando…" : c.status ?? "online"; if (st.textContent !== tx) st.textContent = tx; st.classList.toggle("on", !!ty); }
        // áudio: tocando acelerado, a bolinha corre e a duração vira a posição
        M.forEach((m) => { if (!m.aud) return; const A = m.aud, pl = m.play || [1e9, 1e9], on = t >= pl[0] && t < pl[1], p = prog(t, pl[0], pl[1], ease.linear), heard = t >= pl[0];
          A.bars.forEach((b, j) => b.classList.toggle("on", heard && (j + .5) / A.bars.length <= p));
          set(A.dot, { left: p * 100 + "%", background: heard ? "var(--wa-green)" : "var(--wa-unheard)" });
          const [mm, ss] = (m.dur || "0:42").split(":").map(Number), tot = mm * 60 + ss, sec = on ? Math.floor(p * tot) : tot, txt = Math.floor(sec / 60) + ":" + String(sec % 60).padStart(2, "0");
          if (A.cur.textContent !== txt) A.cur.textContent = txt;
          A.pl.innerHTML !== (on ? I.pause : I.play) && (A.pl.innerHTML = on ? I.pause : I.play);
          A.av.style.display = on ? "none" : ""; A.sp.style.display = on ? "grid" : "none"; set(A.mic, { color: heard ? "var(--wa-green)" : "var(--wa-unheard)" });
          if (A.trx) { const tp = prog(t, m.trx.at, m.trx.at + .4, ease.out); set(A.trx, { height: tp * A.trx.firstChild.offsetHeight + "px", opacity: tp }); } });
        // empilhadas de baixo para cima, como no app: a nova entra embaixo e empurra as outras
        const hs = M.map((m) => m.el.offsetHeight), ws = M.map((m) => prog(t, m.at, m.at + .28, ease.out));
        let tot = 0; M.forEach((m, i) => { tot += (hs[i] + m.gap) * ws[i]; });
        let y0 = HM - 10 - tot, sc = 0;
        if (o.busca) { const b = o.busca; let ya = y0, acc = 0; M.forEach((m, i) => { if (i < b.alvo) acc += (hs[i] + m.gap) * ws[i]; }); ya = y0 + acc + M[b.alvo].gap;
          sc = prog(t, b.t0, b.t1, ease.inOut) * (HM * .45 - (ya + hs[b.alvo] / 2)); }
        let y = y0 + sc;
        M.forEach((m, i) => { y += m.gap * ws[i]; const p = spring(t, m.at, "pop");
          set(m.el, { top: y + "px", opacity: clamp(p * 3), transform: `scale(${lerp(.86, 1, clamp(p, 0, 1.2))})`, visibility: ws[i] > 0 && y + hs[i] > -40 && y < HM + 40 ? "visible" : "hidden" });
          y += hs[i] * ws[i];
          if (m.hlEl) { const ar = Array.isArray(m.hl), a = (ar ? m.hl[0] : m.hl) ?? 1e9, b = ar ? m.hl[1] : null; set(m.hlEl, { opacity: t < a ? 0 : Math.min(prog(t, a, a + .2), b != null ? 1 - prog(t, b, b + .3) : 1 - prog(t, a + 1.6, a + 2.4) * .5) }); } });
      };
    }

    if (tela === "lista") {
      const home = el("div", "wa-home", `<div class="top">WhatsApp<span class="r" style="color:var(--wa-text)">${I.cam}${I.dots}</span></div><div class="sch" style="color:var(--wa-meta)">${I.search}<span>Pesquisar</span></div>
        <div class="chips"><span class="on">Tudo</span><span>Não lidas</span><span>Favoritas</span><span>Grupos</span></div><div class="wa-rows"></div>
        <div class="wa-tabs"><div class="on"><span>${I.chat}</span>Conversas</div><div><span>${svg(20, 20, '<circle cx="10" cy="10" r="7.5" stroke="currentColor" stroke-width="1.8" stroke-dasharray="4 2"/>')}</span>Atualizações</div><div><span>${svg(20, 20, '<circle cx="7" cy="8" r="3" stroke="currentColor" stroke-width="1.8"/><circle cx="14" cy="8" r="3" stroke="currentColor" stroke-width="1.8"/><path d="M2 17c.6-3 2.6-4.5 5-4.5s4.4 1.5 5 4.5M10 13.2c.9-.5 2-.7 4-.7 2.4 0 4.4 1.5 5 4.5" stroke="currentColor" stroke-width="1.8"/>')}</span>Comunidades</div><div><span>${I.call}</span>Ligações</div></div>`);
      S.appendChild(home); const rows = q(home, ".wa-rows");
      const R = (o.conversas || []).map((r) => { const ic = r.ic === "foto" ? I.photo : r.ic === "audio" ? `<span style="color:var(--wa-green)">${I.micS}</span>` : r.ic === "doc" ? I.docS : "";
        const d = el("div", "wa-row" + (r.n ? " un" : ""), `${avatar(r.foto)}<div class="c"><div class="l1"><b>${r.nome}</b><small>${r.hora || "agora"}</small></div><div class="l2">${ic ? `<span style="flex:none;display:flex">${ic}</span>` : ""}<span>${r.prev}</span>${r.n ? `<b class="n">${r.n}</b>` : ""}</div></div>`);
        rows.appendChild(d); return { ...r, el: d, at: r.at ?? -1e9, n: q(d, ".n") }; });
      const old = R.filter((r) => r.at < -1e8); api.rows = R;
      api.update = (t) => {
        R.forEach((r) => { let y = r.at < -1e8 ? old.indexOf(r) * 76 : 0; R.forEach((s) => { if (s !== r && s.at > r.at) y += prog(t, s.at, s.at + .3, ease.inOut) * 76; });
          const p = prog(t, r.at, r.at + .3, ease.out), f = prog(t, r.at, r.at + .25) * (1 - prog(t, r.at + .4, r.at + 1.2));
          set(r.el, { top: y + "px", opacity: r.at < -1e8 ? 1 : p, transform: `translateY(${(1 - p) * -30}px)`, background: `color-mix(in srgb, var(--wa-green) ${f * 14}%, var(--wa-in))`, zIndex: Math.round(10 + r.at) });
          if (r.n) { const b = spring(t, r.at + .12, "pop"); set(r.n, { transform: `scale(${clamp(b, 0, 1.3)})` }); } });
        if (o.toque) { const r = R[o.toque[1]], k = prog(t, o.toque[0], o.toque[0] + .12) * (1 - prog(t, o.toque[0] + .3, o.toque[0] + .6)); if (k > 0) set(r.el, { background: `color-mix(in srgb, var(--wa-icon) ${k * 16}%, var(--wa-in))` }); }
      };
    }

    if (tela === "agenda") {
      // réplica do calendário do Android (visão de dia, tema claro), sem logotipo
      const d = o.dia || {}, [h0, h1] = o.horas || [8, 18], top = 34 + 64 + 86, RH = Math.min(62, (892 - 24 - top - 8) / (h1 - h0 + 1));
      const pg = el("div", "gc-pg", `<div class="gc-top"><span class="mn">${svg(24, 24, '<path d="M3 6h18M3 12h18M3 18h18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>')}</span><b>${d.mes || "Dezembro"}</b><span class="car">${svg(14, 14, '<path d="M3 5l4 4 4-4" stroke="currentColor" stroke-width="1.8" fill="none"/>')}</span><span class="r">${I.search}${svg(22, 22, '<rect x="3" y="4.5" width="16" height="15" rx="2" stroke="currentColor" stroke-width="1.8"/><path d="M3 9h16M7.5 2.5v4M14.5 2.5v4" stroke="currentColor" stroke-width="1.8"/>')}<i class="av"></i></span></div>
        <div class="gc-day"><div class="dd"><small>${d.sem || "QUA"}</small><b>${d.n || "24"}</b></div></div><div class="gc-grid"></div><div class="gc-fab">${svg(26, 26, '<path d="M13 4v18M4 13h18" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/>')}</div>`);
      S.appendChild(pg); const g = q(pg, ".gc-grid"); set(g, { top: top + "px" });
      for (let h = h0; h <= h1; h++) g.appendChild(el("div", "gc-row", `<small>${String(h).padStart(2, "0")}:00</small><i></i>`)), set(g.lastChild, { top: (h - h0) * RH + "px", height: RH + "px" });
      const ev = (o.eventos || []).map((e) => { const x = el("div", "gc-ev" + (e.cor === 2 ? " c2" : ""), `<b>${e.t}</b>${e.s ? `<small>${e.s}</small>` : ""}`); set(x, { top: (e.h - h0) * RH + 1 + "px", height: (e.dur || 1) * RH - 3 + "px" }); g.appendChild(x); return { e, x }; });
      let vz = null; if (o.vazio) { vz = el("div", "gc-vz", o.vazio.txt ? `<b>${o.vazio.txt}</b>${o.vazio.s ? `<small>${o.vazio.s}</small>` : ""}` : null); set(vz, { top: (o.vazio.h - h0) * RH + 1 + "px", height: (o.vazio.dur || 1) * RH - 3 + "px" }); g.appendChild(vz); }
      let nw = null; if (o.agora != null) { nw = el("div", "gc-now", "<i></i>"); set(nw, { top: (o.agora - h0) * RH + "px" }); g.appendChild(nw); }
      api.update = (t) => {
        ev.forEach(({ e, x }) => { const p = prog(t, e.at ?? -1e9, (e.at ?? -1e9) + .3, ease.out); set(x, { opacity: p, transform: `scale(${.94 + .06 * p})` }); });
        if (vz) { const a = o.vazio.at ?? 0, p = prog(t, a, a + .3); set(vz, { opacity: t < a ? 0 : p * (.55 + .45 * (Math.floor((t - a) * 2) % 2 ? 0 : 1)) }); }
      };
    }

    if (tela === "story") {
      // story de rede social genérico (sem logo de app): barras de progresso, autor, foto inteira, texto e campo de resposta
      const st = o.story || {}, n = st.n || 1, idx = st.idx || 0;
      const V = el("div", "wa-sty", `<div class="ph">${st.src ? img(st.src) : ""}</div><div class="sh"></div>
        <div class="bars">${Array.from({ length: n }, (_, i) => `<i><b style="width:${i < idx ? 100 : 0}%"></b></i>`).join("")}</div>
        <div class="au">${avatar(st.foto)}<b>${st.nome || "paciente"}</b><small>${st.tempo || "2 min"}</small><span class="r">${I.dots}${svg(22, 22, '<path d="M5 5l12 12M17 5L5 17" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>')}</span></div>
        ${st.texto ? `<div class="tx" style="top:${st.ty ?? 520}px"><span>${st.texto}</span></div>` : ""}
        <div class="rp"><div class="fd">Enviar mensagem</div>${svg(26, 26, '<path d="M13 22s-8-5-8-11a4.5 4.5 0 018-2.8A4.5 4.5 0 0121 11c0 6-8 11-8 11z" stroke="currentColor" stroke-width="2"/>')}${svg(26, 26, '<path d="M22 4L3 11l7 3 3 7z M10 14l12-10" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>')}</div>`);
      S.insertBefore(V, sb); const bar = qa(V, ".bars b")[idx], ph = q(V, ".ph"), tx = q(V, ".tx");
      const t0 = st.t0 ?? 0, d = st.dur ?? 5;
      api.update = (t) => {
        set(bar, { width: prog(t, t0, t0 + d, ease.linear) * 100 + "%" });
        set(ph, { transform: `scale(${lerp(1.08, 1, prog(t, t0, t0 + d, ease.out))})` });
        if (tx) { const p = spring(t, st.tat ?? t0 + .5, "pop"); set(tx, { opacity: clamp(p * 2), transform: `translateX(-50%) rotate(-3deg) scale(${lerp(.7, 1, clamp(p, 0, 1.15))})` }); }
      };
    }

    if (lock) {
      const L = el("div", "wa-lock", `${o.relogio === false ? "" : `<div class="dt">${o.dia || "terça-feira, 28 de outubro"}</div><div class="clk">${o.relogio || "10:42"}</div>`}`); S.insertBefore(L, sb);
      const N = (o.notifs || []).map((n) => { const d = el("div", "wa-nt", `<div class="ap" style="color:var(--paper)">${I.chat}</div><div class="c"><div class="h"><span>${n.app || "WhatsApp"}</span><span>•</span><span>agora</span></div><b>${n.nome}</b><p>${n.txt}</p></div>`);
        L.appendChild(d); return { ...n, el: d, at: n.at ?? -1e9 }; });
      const top0 = o.relogio === false ? 70 : 240;
      api.update = (t) => {
        const hs = N.map((n) => n.el.offsetHeight + 10);
        N.forEach((n, i) => { let y = top0; N.forEach((s, j) => { if (j !== i && s.at > n.at) y += prog(t, s.at, s.at + .3, ease.inOut) * hs[j]; });
          const p = spring(t, n.at, "pop"); set(n.el, { top: y + "px", opacity: clamp(p * 2), transform: `translateY(${(1 - clamp(p)) * -40}px) scale(${lerp(.9, 1, clamp(p, 0, 1.1))})` }); });
      };
    }
    return api;
  }
  // espera as fotos (perfil e mensagens) carregarem antes do primeiro quadro
  const ready = () => Promise.all([...document.querySelectorAll(".wa-scr img")].map((i) => i.decode().catch(() => {})));
  window.WA = { phone, icons: I, ready };
})();
