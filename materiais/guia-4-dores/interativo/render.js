// Renderiza guia.html em A4 e guarda a posição dos campos preenchíveis (data-campo) para o campos.py.
// Uso: node render.js [saida.pdf]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const out = process.argv[2] || path.join(__dirname, 'guia-4-dores.pdf');
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, 'guia.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  const campos = await p.evaluate(() => {
    const pags = [...document.querySelectorAll('.page')];
    const r = [];
    document.querySelectorAll('[data-campo]').forEach(el => {
      const pg = el.closest('.page');
      const i = pags.indexOf(pg);
      const a = el.getBoundingClientRect(), o = pg.getBoundingClientRect();
      r.push({ nome: el.dataset.campo, tipo: el.dataset.tipo || 'texto', dica: el.dataset.dica || '', pagina: i,
               x: a.left - o.left, y: a.top - o.top, w: a.width, h: a.height });
    });
    return r;
  });
  fs.writeFileSync(path.join(__dirname, 'campos.json'), JSON.stringify(campos, null, 1));
  await p.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
  await b.close();
  console.log('pdf', out, campos.length, 'campos');
})();
