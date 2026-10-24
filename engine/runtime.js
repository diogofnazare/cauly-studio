/* ============================================================
   Cauly Motion Runtime
   Toda peça (estática ou animada) é uma página HTML com uma função
   pura `seek(t)`. O render (engine/render.py) chama seek frame a frame
   e captura. No navegador, a mesma página toca com uma barra de preview.

   Regras (MOTION.md §1): nada de transição CSS, timers, Math.random ou Date.
   ============================================================ */
(function () {
  const params = new URLSearchParams(location.search);
  const RENDER = params.has("render");

  /* ---------- matemática ---------- */
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const lerp = (a, b, p) => a + (b - a) * p;

  // cubic-bezier igual ao CSS (resolve x por Newton + bisseção)
  function bezier(x1, y1, x2, y2) {
    const cx = 3 * x1, bx = 3 * (x2 - x1) - cx, ax = 1 - cx - bx;
    const cy = 3 * y1, by = 3 * (y2 - y1) - cy, ay = 1 - cy - by;
    const sx = (u) => ((ax * u + bx) * u + cx) * u;
    const sy = (u) => ((ay * u + by) * u + cy) * u;
    const dx = (u) => (3 * ax * u + 2 * bx) * u + cx;
    return (x) => {
      if (x <= 0) return 0; if (x >= 1) return 1;
      let u = x;
      for (let i = 0; i < 8; i++) { const e = sx(u) - x; if (Math.abs(e) < 1e-6) return sy(u); const d = dx(u); if (Math.abs(d) < 1e-6) break; u -= e / d; }
      let lo = 0, hi = 1; u = x;
      while (hi - lo > 1e-6) { const v = sx(u); if (v < x) lo = u; else hi = u; u = (lo + hi) / 2; }
      return sy(u);
    };
  }
  const ease = {
    out: bezier(0.16, 1, 0.3, 1),
    in: bezier(0.6, 0, 0.9, 0.35),
    inOut: bezier(0.65, 0, 0.35, 1),
    overshoot: bezier(0.55, 0, 0.2, 1.12),
    linear: (x) => x,
  };

  // progresso 0..1 entre t0 e t1 com easing
  const prog = (t, t0, t1, e = ease.out) => e(clamp((t - t0) / (t1 - t0)));
  // entra em [a0,a1], sai em [b0,b1]  → 0..1..0
  const inOut = (t, a0, a1, b0, b1) => Math.min(prog(t, a0, a1, ease.out), 1 - prog(t, b0, b1, ease.in));

  // mola fechada (oscilador amortecido) — MOTION.md §3
  const SPRINGS = {
    settle: [14, 140, 0.8], calm: [18, 180, 1.0], notch: [12, 190, 0.75],
    pop: [10, 220, 0.7], hero: [8, 200, 1.0],
  };
  function spring(t, start, preset = "settle") {
    const [c, k, m] = Array.isArray(preset) ? preset : SPRINGS[preset];
    const s = t - start; if (s <= 0) return 0;
    const w0 = Math.sqrt(k / m), z = c / (2 * Math.sqrt(k * m));
    if (z < 1) {
      const wd = w0 * Math.sqrt(1 - z * z);
      return 1 - Math.exp(-z * w0 * s) * (Math.cos(wd * s) + (z * w0 / wd) * Math.sin(wd * s));
    }
    return 1 - Math.exp(-w0 * s) * (1 + w0 * s);
  }

  // aleatório determinístico
  const rand = (n) => { const x = Math.sin(n * 12.9898 + 78.233) * 43758.5453; return x - Math.floor(x); };

  /* ---------- DOM helpers ---------- */
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  // quebra um elemento em palavras mascaradas (para mask-reveal)
  // aceita **palavra** = verde; *palavra* não muda o estilo (itálico abolido em 24/10/2026)
  function words(el) {
    if (el.dataset.split) return $$(".w > span", el);
    const raw = el.textContent.trim();
    el.innerHTML = "";
    // segmentos com estilo: **verde**, *itálico*, texto normal (ênfase pode ter várias palavras)
    const segs = []; let last = 0; const re = /\*\*(.+?)\*\*|\*(.+?)\*/gs; let m;
    while ((m = re.exec(raw))) { if (m.index > last) segs.push([raw.slice(last, m.index), ""]); segs.push([m[1] ?? m[2], m[1] != null ? "accent" : "em"]); last = re.lastIndex; }
    if (last < raw.length) segs.push([raw.slice(last), ""]);
    segs.forEach(([txt, cls]) => {
      txt.split(/(\n|[ \t]+)/).forEach((tok) => {
        if (!tok) return;
        if (tok === "\n") { el.appendChild(document.createElement("br")); return; }
        if (/^[ \t]+$/.test(tok)) { el.appendChild(document.createTextNode(" ")); return; }
        const w = document.createElement("span"); w.className = "w";
        const i = document.createElement("span"); if (cls) i.className = cls;
        i.textContent = tok; w.appendChild(i); el.appendChild(w);
      });
    });
    el.dataset.split = "1";
    return $$(".w > span", el);
  }
  // marca **verde** num texto estático (sem animar); *...* fica neutro
  function rich(s) {
    return String(s)
      .replace(/\*\*(.+?)\*\*/g, '<span class="accent">$1</span>')
      .replace(/\*(.+?)\*/g, '<span class="em">$1</span>')
      .replace(/\n/g, "<br>");
  }
  // revela palavras: começa em t0, stagger 0.09s, cada uma 0.8s
  function revealWords(spans, t, t0, { stagger = 0.09, dur = 0.8, out = null } = {}) {
    spans.forEach((s, i) => {
      const p = prog(t, t0 + i * stagger, t0 + i * stagger + dur, ease.out);
      let q = 1; if (out) q = 1 - prog(t, out + i * 0.03, out + i * 0.03 + dur / 2, ease.in);
      const y = (1 - p) * 110 + (1 - q) * -110;
      s.style.transform = `translateY(${y}%) rotate(${(1 - p) * 4}deg)`;
    });
  }
  const set = (el, o) => { if (!el) return; for (const k in o) el.style[k] = o[k]; };

  /* ---------- logo ---------- */
  // usa brand/logo/cauly-logo.svg se existir; senão placeholder tipográfico
  // Lockup oficial (como nas réplicas da plataforma): folha + "Cauly" em DM Serif Display.
  // Arquivos em brand/logo/ (copiados do repositório de produto; não redesenhar).
  function logo(el, base, variant = "dark") {
    const file = variant === "light" ? "cauly-logo-mark-light.png" : "cauly-logo-mark.png";
    el.classList.add("logo-lockup");
    el.innerHTML = '<img class="logo-mark" alt="" src="' + base + "brand/logo/" + file + '"><span class="logo-type">Cauly</span>';
    const img = el.querySelector("img");
    if (!img.complete) { Cauly.__pending++; const done = () => Cauly.__pending--; img.onload = done; img.onerror = () => { img.remove(); done(); }; }
  }

  /* ---------- grão determinístico ---------- */
  function grain(canvas, t, opacity = 0.06) {
    const ctx = canvas.getContext("2d"), w = canvas.width = 270, h = canvas.height = Math.round(270 * canvas.clientHeight / Math.max(1, canvas.clientWidth));
    const img = ctx.createImageData(w, h), seed = Math.floor(t * 12); // "on twos" a 24fps
    for (let i = 0; i < img.data.length; i += 4) {
      const v = rand(i * 0.37 + seed * 101.7) * 255;
      img.data[i] = img.data[i + 1] = img.data[i + 2] = v; img.data[i + 3] = 255;
    }
    ctx.putImageData(img, 0, 0); canvas.style.opacity = opacity;
  }

  /* ---------- dados ---------- */
  async function loadData(defaults) {
    const src = params.get("data");
    if (!src) return defaults;
    const r = await fetch(src); const d = await r.json();
    return Object.assign({}, defaults, d);
  }

  /* ---------- palco ---------- */
  // Cauly.stage({ width, height, duration, fps, timeline, seek, slides? })
  async function stage(cfg) {
    window.WIDTH = cfg.width; window.HEIGHT = cfg.height;
    window.DURATION = cfg.duration || 0; window.FPS = cfg.fps || 30;
    window.TIMELINE = cfg.timeline || {};
    window.SLIDES = cfg.slides || 0;
    window.seek = async (t) => { await cfg.seek(t); };
    if (cfg.showSlide) window.showSlide = async (i) => { await cfg.showSlide(i); };
    const root = document.documentElement;
    root.style.setProperty("--w", cfg.width + "px"); root.style.setProperty("--h", cfg.height + "px");
    await document.fonts.ready;
    while (Cauly.__pending > 0) await new Promise((r) => setTimeout(r, 20));
    await window.seek(cfg.posterAt ?? 0);
    window.__ready = true;
    if (!RENDER) preview(cfg);
  }

  // preview no navegador: escala para caber, play/pause, scrub, slides
  function preview(cfg) {
    document.body.classList.add("preview");
    const frame = $("#frame");
    const fit = () => { const s = Math.min((innerWidth - 40) / cfg.width, (innerHeight - 110) / cfg.height); frame.style.transform = `scale(${s})`; frame.parentElement.style.height = cfg.height * s + "px"; frame.parentElement.style.width = cfg.width * s + "px"; };
    const wrap = document.createElement("div"); wrap.className = "pv-wrap"; frame.parentNode.insertBefore(wrap, frame); wrap.appendChild(frame);
    const bar = document.createElement("div"); bar.className = "pv-bar"; document.body.appendChild(bar);
    addEventListener("resize", fit); fit();
    if (cfg.slides) {
      let i = 0;
      bar.innerHTML = `<button id="pv-prev">←</button><span id="pv-n"></span><button id="pv-next">→</button>`;
      const go = async (d) => { i = (i + d + cfg.slides) % cfg.slides; await window.showSlide(i); $("#pv-n").textContent = `${i + 1} / ${cfg.slides}`; };
      $("#pv-prev").onclick = () => go(-1); $("#pv-next").onclick = () => go(1); go(0);
      addEventListener("keydown", (e) => { if (e.key === "ArrowRight") go(1); if (e.key === "ArrowLeft") go(-1); });
      return;
    }
    if (!cfg.duration) { bar.remove(); return; }
    bar.innerHTML = `<button id="pv-play">❚❚</button><input id="pv-scrub" type="range" min="0" max="${cfg.duration}" step="0.001" value="0"><span id="pv-t">0.00s</span>`;
    let playing = true, t0 = performance.now(), cur = 0;
    $("#pv-play").onclick = () => { playing = !playing; $("#pv-play").textContent = playing ? "❚❚" : "▶"; t0 = performance.now() - cur * 1000; };
    $("#pv-scrub").oninput = (e) => { playing = false; $("#pv-play").textContent = "▶"; cur = +e.target.value; window.seek(cur); $("#pv-t").textContent = cur.toFixed(2) + "s"; };
    const loop = () => {
      if (playing) { cur = ((performance.now() - t0) / 1000) % cfg.duration; window.seek(cur); $("#pv-scrub").value = cur; $("#pv-t").textContent = cur.toFixed(2) + "s"; }
      requestAnimationFrame(loop);
    };
    requestAnimationFrame(loop);
  }

  window.Cauly = { __pending: 0, RENDER, params, clamp, lerp, bezier, ease, prog, inOut, spring, SPRINGS, rand, $, $$, words, rich, revealWords, set, logo, grain, loadData, stage };
})();
