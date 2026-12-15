/* FIGURAS dos Reels quadro (02/11/2026): pessoas e objetos em ilustração plana, só com cores de brand/tokens.css.
   Cada figura é { vb: [w, h], svg(o) } e a âncora é a base no centro (x, y do brief = pé da figura).
   A pessoa tem expressões e mãos que trocam no tempo (expr), fala (boca abre e fecha) e pisca; ver anima().
   Diego, 02/11: "transformar em motion e figura tudo o que tivermos para falar", não só texto. */
(function () {
  const V = (n) => `var(--${n})`;
  const INK = V("ink"), PAPER = V("paper"), MOSS = V("moss"), SOFT = V("green-soft"), BORDER = V("border");

  /* ---------- pessoa ---------- */
  // o: { pele: "a"|"b", cabelo: "longo"|"coque"|"curto", roupa: "moss"|"clara", jaleco: bool }
  function pessoa(o = {}) {
    const pele = o.pele === "b" ? V("ilu-pele-b") : V("ilu-pele"), pele2 = o.pele === "b" ? V("ilu-pele-b2") : V("ilu-pele-2");
    const cab = o.cabeloCor === 2 ? V("ilu-cabelo-2") : V("ilu-cabelo");
    const roupa = o.roupa === "clara" ? V("ilu-roupa-2") : MOSS;
    const tras = { longo: `<path d="M98 210 C88 110 140 78 200 78 C262 78 312 110 302 210 L318 360 C300 392 250 392 238 370 L238 280 L162 280 L162 370 C150 392 100 392 82 360 Z" fill="${cab}"/>`,
      coque: `<circle cx="200" cy="82" r="46" fill="${cab}"/>`, curto: "" }[o.cabelo || "longo"];
    const frente = { longo: `<path d="M106 196 C104 118 150 92 204 94 C258 96 300 124 296 196 C270 168 236 146 196 140 C170 160 132 178 106 196 Z" fill="${cab}"/>`,
      coque: `<path d="M108 190 C106 120 150 96 202 96 C256 96 298 124 294 190 C262 150 228 134 198 132 C166 136 132 156 108 190 Z" fill="${cab}"/>`,
      curto: `<path d="M106 200 C96 110 150 88 204 90 C262 92 306 120 296 200 C286 162 262 140 232 136 C200 150 150 150 120 150 C112 166 108 182 106 200 Z" fill="${cab}"/>` }[o.cabelo || "longo"];
    const jal = o.jaleco ? `<path d="M64 500 C64 392 118 344 170 336 L200 420 L230 336 C282 344 336 392 336 500 Z" fill="${PAPER}" stroke="${BORDER}" stroke-width="4"/>
      <path d="M170 336 L200 420 L230 336" fill="none" stroke="${BORDER}" stroke-width="4"/><rect x="250" y="410" width="44" height="8" rx="4" fill="${MOSS}"/>` : "";
    return `
    <g class="corpo">
      ${tras}
      <path d="M60 500 C60 388 118 338 200 338 C282 338 340 388 340 500 Z" fill="${roupa}"/>${jal}
      <path d="M172 270 L228 270 L230 344 C214 356 186 356 170 344 Z" fill="${pele2}"/>
    </g>
    <g class="cabeca">
      <ellipse cx="108" cy="214" rx="16" ry="22" fill="${pele2}"/><ellipse cx="292" cy="214" rx="16" ry="22" fill="${pele2}"/>
      <ellipse class="rosto" cx="200" cy="200" rx="92" ry="104" fill="${pele}"/>
      <ellipse class="enjoo" cx="200" cy="214" rx="90" ry="88" fill="${V("ilu-enjoo")}" opacity="0"/>
      ${frente}
      <g class="bochechas" opacity=".55"><circle cx="146" cy="242" r="16" fill="${V("ilu-bochecha")}"/><circle cx="254" cy="242" r="16" fill="${V("ilu-bochecha")}"/></g>
      <g class="olhos"><ellipse cx="164" cy="208" rx="9" ry="11" fill="${INK}"/><ellipse cx="236" cy="208" rx="9" ry="11" fill="${INK}"/></g>
      <g class="olhos-fechados" opacity="0" fill="none" stroke="${INK}" stroke-width="5" stroke-linecap="round"><path d="M152 210 Q164 220 176 210"/><path d="M224 210 Q236 220 248 210"/></g>
      <g fill="none" stroke="${INK}" stroke-width="6" stroke-linecap="round">
        <g class="e e-neutro"><path d="M148 178 Q164 170 180 176"/><path d="M220 176 Q236 170 252 178"/></g>
        <g class="e e-duvida"><path d="M148 182 Q164 178 180 182"/><path d="M220 168 Q238 156 254 166"/></g>
        <g class="e e-enjoo"><path d="M150 172 Q166 176 180 186"/><path d="M220 186 Q234 176 250 172"/></g>
        <g class="e e-nojo"><path d="M148 172 L180 186"/><path d="M220 186 L252 172"/></g>
        <g class="e e-cansada"><path d="M148 184 Q164 178 180 182"/><path d="M220 182 Q236 178 252 184"/></g>
      </g>
      <g class="boca">
        <path class="m m-sorri" d="M176 252 Q200 272 224 252" fill="none" stroke="${V("ilu-boca")}" stroke-width="6" stroke-linecap="round"/>
        <g class="m m-fala"><path d="M174 246 Q200 290 226 246 Z" fill="${V("ilu-boca")}"/><path d="M186 266 Q200 278 214 266 Q200 262 186 266 Z" fill="${V("ilu-bochecha")}"/></g>
        <path class="m m-duvida" d="M184 260 Q200 254 222 262" fill="none" stroke="${V("ilu-boca")}" stroke-width="6" stroke-linecap="round"/>
        <g class="m m-enjoo"><path d="M178 262 Q186 252 194 262 Q202 272 210 262 Q218 252 224 262" fill="none" stroke="${V("ilu-boca")}" stroke-width="6" stroke-linecap="round"/></g>
        <path class="m m-nojo" d="M174 266 L186 256 L200 266 L214 256 L226 266" fill="none" stroke="${V("ilu-boca")}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        <path class="m m-cansada" d="M182 264 Q200 256 218 264" fill="none" stroke="${V("ilu-boca")}" stroke-width="6" stroke-linecap="round"/>
      </g>
    </g>
    <g class="maos">
      <g class="h h-boca"><path d="M150 500 C150 420 160 340 176 300 L226 300 C234 340 236 420 236 500 Z" fill="${roupa}"/><ellipse cx="200" cy="262" rx="50" ry="38" fill="${pele}" stroke="${pele2}" stroke-width="6"/><path d="M164 250 Q200 236 236 250 M168 270 Q200 258 232 270" fill="none" stroke="${pele2}" stroke-width="5" stroke-linecap="round"/></g>
      <g class="h h-queixo"><path d="M250 500 C250 430 262 360 262 330 L300 330 C304 380 300 440 300 500 Z" fill="${roupa}"/><ellipse cx="256" cy="304" rx="34" ry="30" fill="${pele}"/><rect x="236" y="264" width="16" height="44" rx="8" fill="${pele}" transform="rotate(-18 244 286)"/></g>
      <g class="h h-palma"><path d="M300 500 C306 440 330 400 346 372 L382 386 C374 420 352 460 344 500 Z" fill="${roupa}"/><rect x="330" y="282" width="64" height="86" rx="30" fill="${pele}" transform="rotate(14 362 325)"/><rect x="334" y="250" width="14" height="44" rx="7" fill="${pele}" transform="rotate(4 341 272)"/><rect x="352" y="244" width="14" height="48" rx="7" fill="${pele}" transform="rotate(10 359 268)"/><rect x="370" y="250" width="14" height="44" rx="7" fill="${pele}" transform="rotate(18 377 272)"/></g>
      <g class="h h-testa"><path d="M290 500 C292 420 280 300 262 240 L222 250 C236 310 246 420 250 500 Z" fill="${roupa}"/><ellipse cx="226" cy="168" rx="58" ry="34" fill="${pele}" transform="rotate(-18 226 168)"/></g>
      <g class="h h-tchau"><path d="M300 500 C306 430 320 360 330 300 L366 304 C364 370 352 440 344 500 Z" fill="${roupa}"/><rect x="318" y="210" width="62" height="92" rx="30" fill="${pele}"/><rect x="322" y="176" width="13" height="46" rx="6.5" fill="${pele}"/><rect x="338" y="168" width="13" height="50" rx="6.5" fill="${pele}"/><rect x="354" y="172" width="13" height="48" rx="6.5" fill="${pele}"/><rect x="370" y="186" width="12" height="40" rx="6" fill="${pele}"/></g>
    </g>
    <g class="x x-gota" opacity="0"><path d="M300 150 C300 150 284 172 284 182 A16 16 0 0 0 316 182 C316 172 300 150 300 150 Z" fill="${V("ilu-gota")}"/></g>
    <g class="x x-espiral" opacity="0" fill="none" stroke="${MOSS}" stroke-width="6" stroke-linecap="round"><path d="M70 120 a14 14 0 1 1 14 14 a24 24 0 1 1 -24 -24"/><path d="M330 96 a12 12 0 1 1 12 12 a20 20 0 1 1 -20 -20"/></g>
    <g class="x x-interroga" opacity="0" font-family="var(--sans)" font-weight="700" fill="${MOSS}"><text x="300" y="110" font-size="92">?</text><text x="62" y="140" font-size="64">?</text></g>`;
  }
  // expressões: quais sobrancelhas, boca, mão e extras ficam visíveis
  const EXPR = {
    neutro: { e: "neutro", m: "sorri" }, fala: { e: "neutro", m: "fala" }, sorri: { e: "neutro", m: "sorri" },
    duvida: { e: "duvida", m: "duvida", h: "queixo", x: ["interroga"] },
    enjoo: { e: "enjoo", m: "nenhuma", h: "boca", x: ["gota", "espiral"], enjoo: 1 },
    nojo: { e: "nojo", m: "nojo", h: "palma" }, cansada: { e: "cansada", m: "cansada", h: "testa", fecha: 1 },
    tchau: { e: "neutro", m: "sorri", h: "tchau" },
  };
  // anima a pessoa em t: o.expr = [{at, e}], o.fala = [[t0, t1], ...]
  function animaPessoa(el, t, o, i) {
    const ex = (o.expr || [{ at: -9, e: o.e || "neutro" }]).filter((k) => t >= k.at).slice(-1)[0] || { e: "neutro", at: -9 };
    const E = EXPR[ex.e] || EXPR.neutro, dt = t - ex.at, pop = Math.min(1, dt / .15);
    const falando = (o.fala || []).some(([a, b]) => t >= a && t <= b);
    const boca = falando && !E.h ? (Math.sin(t * 26 + i) > -.1 ? "fala" : "sorri") : E.m;
    el.querySelectorAll(".e").forEach((g) => (g.style.opacity = g.classList.contains("e-" + E.e) ? 1 : 0));
    el.querySelectorAll(".m").forEach((g) => (g.style.opacity = g.classList.contains("m-" + boca) ? 1 : 0));
    el.querySelectorAll(".h").forEach((g) => { const on = g.classList.contains("h-" + E.h); g.style.opacity = on ? 1 : 0;
      g.style.transform = on ? `translateY(${(1 - pop) * 60}px)` : ""; if (on && E.h === "tchau") { g.style.transformOrigin = "340px 300px"; g.style.transform += ` rotate(${Math.sin(t * 9) * 12}deg)`; } });
    el.querySelectorAll(".x").forEach((g) => { const on = (E.x || []).some((k) => g.classList.contains("x-" + k)); g.style.opacity = on ? pop : 0;
      if (on && g.classList.contains("x-espiral")) g.querySelectorAll("path").forEach((p, k) => { p.style.transformBox = "fill-box"; p.style.transformOrigin = "center"; p.style.transform = `rotate(${dt * (k ? -150 : 150)}deg)`; });
      if (on && g.classList.contains("x-gota")) g.style.transform = `translateY(${(dt * 40) % 40}px)`;
      if (on && g.classList.contains("x-interroga")) g.style.transform = `translateY(${Math.sin(t * 4) * 8}px)`; });
    el.querySelector(".enjoo").style.opacity = E.enjoo ? .85 * pop : 0;
    // pisca a cada ~3 s (determinístico) ou fica de olho fechado na expressão cansada
    const pis = ((t + i * .7) % 3.1) < .12; const fecha = E.fecha || pis;
    el.querySelector(".olhos").style.opacity = fecha ? 0 : 1; el.querySelector(".olhos-fechados").style.opacity = fecha ? 1 : 0;
    // cabeça mexe de leve; falando, balança mais; enjoo, oscila
    const cab = el.querySelector(".cabeca"); cab.style.transformOrigin = "200px 300px";
    cab.style.transform = `rotate(${(falando ? Math.sin(t * 7) * 3 : Math.sin(t * 1.6 + i) * 1.5) + (E.enjoo ? Math.sin(t * 3) * 4 : 0) + (ex.e === "duvida" ? 6 : 0)}deg)`;
  }

  /* ---------- objetos ---------- */
  const F = {
    pessoa: { vb: [400, 500], svg: pessoa, anima: animaPessoa },
    leite: { vb: [220, 320], svg: () => `
      <path d="M30 100 L110 40 L190 100 Z" fill="${PAPER}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>
      <rect x="92" y="18" width="36" height="26" rx="4" fill="${PAPER}" stroke="${INK}" stroke-width="5"/>
      <rect x="30" y="100" width="160" height="210" rx="6" fill="${PAPER}" stroke="${INK}" stroke-width="5"/>
      <rect x="30" y="196" width="160" height="70" fill="${MOSS}"/>
      <text x="110" y="244" text-anchor="middle" font-family="var(--sans)" font-weight="700" font-size="40" letter-spacing="2" fill="${PAPER}">LEITE</text>
      <path d="M110 120 C110 120 88 150 88 164 A22 22 0 0 0 132 164 C132 150 110 120 110 120 Z" fill="${V("ilu-gota")}"/>
      <rect x="30" y="100" width="160" height="210" rx="6" fill="none" stroke="${INK}" stroke-width="5"/>` },
    copo: { vb: [160, 220], svg: () => `
      <path d="M24 20 L136 20 L122 206 L38 206 Z" fill="${PAPER}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>
      <path d="M30 70 L130 70 L122 200 L38 200 Z" fill="${V("surface")}"/><path d="M30 70 Q55 60 80 70 T130 70" fill="none" stroke="${INK}" stroke-width="4"/>` },
    peixe: { vb: [300, 170], svg: () => `
      <path d="M40 85 C80 20 190 18 236 85 C190 152 80 150 40 85 Z" fill="${V("ilu-gota")}" stroke="${INK}" stroke-width="5"/>
      <path d="M236 85 L292 40 L284 85 L292 130 Z" fill="${V("ilu-gota")}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>
      <circle cx="88" cy="74" r="9" fill="${INK}"/><path d="M130 50 Q150 85 130 120" fill="none" stroke="${INK}" stroke-width="4"/>` },
    haltere: { vb: [320, 140], svg: () => `
      <rect x="70" y="58" width="180" height="24" rx="10" fill="${INK}"/>
      <rect x="22" y="18" width="56" height="104" rx="14" fill="${MOSS}" stroke="${INK}" stroke-width="5"/><rect x="242" y="18" width="56" height="104" rx="14" fill="${MOSS}" stroke="${INK}" stroke-width="5"/>` },
    lua: { vb: [300, 240], svg: () => `
      <ellipse cx="150" cy="190" rx="130" ry="36" fill="${PAPER}" stroke="${INK}" stroke-width="5"/><ellipse cx="150" cy="184" rx="78" ry="18" fill="none" stroke="${BORDER}" stroke-width="5"/>
      <path d="M196 20 A64 64 0 1 0 250 110 A50 50 0 1 1 196 20 Z" fill="${V("obj-luz")}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>` },
    caderno: { vb: [260, 320], svg: () => `
      <rect x="30" y="14" width="214" height="292" rx="12" fill="${V("obj-caderno")}" stroke="${INK}" stroke-width="5"/>
      ${[0, 1, 2, 3, 4].map((k) => `<path d="M64 ${80 + k * 44} H220" stroke="${V("obj-pauta")}" stroke-width="5"/>`).join("")}
      ${[0, 1, 2, 3, 4, 5].map((k) => `<rect x="14" y="${36 + k * 44}" width="34" height="12" rx="6" fill="${INK}"/>`).join("")}
      <path d="M70 72 q20 -14 40 0 t40 0" fill="none" stroke="${V("obj-tinta")}" stroke-width="5" stroke-linecap="round"/>
      <path d="M70 160 q14 -10 28 0 t28 0" fill="none" stroke="${V("obj-tinta")}" stroke-width="5" stroke-linecap="round"/>` },
    celular: { vb: [220, 400], svg: () => `
      <rect x="10" y="10" width="200" height="380" rx="34" fill="${INK}"/><rect x="22" y="36" width="176" height="330" rx="20" fill="${V("obj-tela")}"/>
      <rect x="84" y="18" width="52" height="10" rx="5" fill="${V("obj-celular-borda")}"/>
      <rect x="36" y="70" width="120" height="44" rx="16" fill="${PAPER}"/><rect x="64" y="128" width="120" height="44" rx="16" fill="${SOFT}"/>
      <rect class="audio" x="36" y="186" width="140" height="50" rx="18" fill="${PAPER}"/><circle cx="58" cy="211" r="10" fill="${MOSS}"/>
      ${[0, 1, 2, 3, 4, 5, 6].map((k) => `<rect x="${76 + k * 13}" y="${211 - [6, 12, 9, 15, 7, 11, 5][k]}" width="6" height="${[6, 12, 9, 15, 7, 11, 5][k] * 2}" rx="3" fill="${V("muted")}"/>`).join("")}` },
    nuvem: { vb: [340, 280], svg: () => `
      <path d="M80 180 C30 180 26 112 80 108 C80 56 150 36 182 76 C206 40 280 52 280 108 C330 116 324 182 270 182 Z" fill="${PAPER}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>
      <circle cx="96" cy="218" r="16" fill="${PAPER}" stroke="${INK}" stroke-width="5"/><circle cx="66" cy="252" r="9" fill="${PAPER}" stroke="${INK}" stroke-width="5"/>` },
    folha: { vb: [300, 380], svg: (o = {}) => `
      <rect x="14" y="14" width="272" height="352" rx="12" fill="${PAPER}" stroke="${INK}" stroke-width="5"/>
      <rect x="44" y="50" width="${o.tit ?? 150}" height="18" rx="9" fill="${INK}"/>
      ${[0, 1, 2, 3, 4].map((k) => `<rect class="ln${k}" x="44" y="${110 + k * 50}" width="${[190, 150, 210, 170, 120][k]}" height="14" rx="7" fill="${o.vazia ? BORDER : V("muted")}" opacity="${o.vazia ? .6 : 1}"/>`).join("")}` },
    pao: { vb: [280, 170], svg: () => `
      <path d="M30 120 C20 60 80 30 140 30 C200 30 262 60 250 120 C246 150 34 150 30 120 Z" fill="${V("obj-pasta")}" stroke="${INK}" stroke-width="5"/>
      <path d="M90 60 L104 92 M136 52 L150 86 M182 60 L196 92" stroke="${V("obj-pasta-2")}" stroke-width="8" stroke-linecap="round"/>` },
    ovo: { vb: [240, 200], svg: () => `
      <path d="M40 110 C20 50 90 20 130 40 C190 20 230 80 200 130 C190 180 80 190 40 110 Z" fill="${PAPER}" stroke="${INK}" stroke-width="5"/><circle cx="124" cy="104" r="36" fill="${V("obj-pasta")}" stroke="${INK}" stroke-width="5"/>` },
    tapioca: { vb: [280, 180], svg: () => `
      <path d="M24 150 A116 116 0 0 1 256 150 Z" fill="${V("surface")}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>
      <path d="M60 150 A80 80 0 0 1 220 150" fill="none" stroke="${BORDER}" stroke-width="6"/><circle cx="104" cy="104" r="6" fill="${BORDER}"/><circle cx="170" cy="84" r="5" fill="${BORDER}"/>` },
    xicara: { vb: [260, 240], svg: () => `
      <path d="M100 30 q-14 -16 0 -30 M140 34 q-14 -16 0 -30" fill="none" stroke="${V("muted")}" stroke-width="6" stroke-linecap="round" class="vapor"/>
      <ellipse cx="130" cy="212" rx="112" ry="20" fill="${PAPER}" stroke="${INK}" stroke-width="5"/>
      <path d="M40 70 L220 70 L204 170 C200 196 60 196 56 170 Z" fill="${PAPER}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>
      <path d="M218 92 C262 92 262 150 210 150" fill="none" stroke="${INK}" stroke-width="10"/><ellipse cx="130" cy="72" rx="88" ry="12" fill="${V("obj-madeira")}"/>` },
    sol: { vb: [240, 240], svg: () => `
      <g class="raios" stroke="${V("obj-pasta-2")}" stroke-width="12" stroke-linecap="round">${[0, 1, 2, 3, 4, 5, 6, 7].map((k) => { const a = k * Math.PI / 4; return `<path d="M${120 + Math.cos(a) * 80} ${120 + Math.sin(a) * 80} L${120 + Math.cos(a) * 108} ${120 + Math.sin(a) * 108}"/>`; }).join("")}</g>
      <circle cx="120" cy="120" r="58" fill="${V("obj-pasta")}" stroke="${INK}" stroke-width="5"/>` },
    tigela: { vb: [280, 200], svg: () => `
      ${[0, 1, 2, 3, 4, 5, 6, 7, 8].map((k) => `<ellipse cx="${60 + k * 20}" cy="${78 - Math.sin(k / 8 * Math.PI) * 26}" rx="22" ry="14" fill="${PAPER}" stroke="${BORDER}" stroke-width="3"/>`).join("")}
      <path d="M20 84 L260 84 C252 160 200 190 140 190 C80 190 28 160 20 84 Z" fill="${MOSS}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>` },
    balanca: { vb: [280, 260], svg: () => `
      <ellipse cx="140" cy="40" rx="110" ry="20" fill="${PAPER}" stroke="${INK}" stroke-width="5"/><rect x="126" y="50" width="28" height="40" fill="${INK}"/>
      <rect x="30" y="86" width="220" height="160" rx="28" fill="${PAPER}" stroke="${INK}" stroke-width="5"/>
      <circle cx="140" cy="170" r="54" fill="${V("surface")}" stroke="${INK}" stroke-width="5"/>
      <g class="ponteiro"><path d="M140 170 L140 126" stroke="${MOSS}" stroke-width="8" stroke-linecap="round"/></g><circle cx="140" cy="170" r="8" fill="${INK}"/>` },
    livro: { vb: [300, 240], svg: () => `
      <path d="M150 40 C110 20 50 20 20 34 L20 214 C50 200 110 200 150 220 Z" fill="${PAPER}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>
      <path d="M150 40 C190 20 250 20 280 34 L280 214 C250 200 190 200 150 220 Z" fill="${PAPER}" stroke="${INK}" stroke-width="5" stroke-linejoin="round"/>
      ${[0, 1, 2, 3].map((k) => `<path d="M42 ${70 + k * 34} H128 M172 ${70 + k * 34} H258" stroke="${BORDER}" stroke-width="5"/>`).join("")}<path d="M85 60 V190 M215 60 V190" stroke="${BORDER}" stroke-width="5"/>` },
    lupa: { vb: [220, 220], svg: () => `
      <circle cx="90" cy="90" r="62" fill="${V("ilu-gota")}" fill-opacity=".35" stroke="${INK}" stroke-width="12"/><path d="M136 136 L196 196" stroke="${INK}" stroke-width="22" stroke-linecap="round"/>` },
    porta: { vb: [260, 420], svg: () => `
      <rect x="10" y="10" width="240" height="404" rx="6" fill="${V("obj-tecla-2")}" stroke="${INK}" stroke-width="5"/>
      <g class="folha-porta"><rect x="26" y="24" width="208" height="390" rx="4" fill="${V("obj-madeira")}" stroke="${INK}" stroke-width="5"/>
      <rect x="54" y="56" width="152" height="130" rx="6" fill="none" stroke="${V("obj-pasta-tinta")}" stroke-width="5"/><rect x="54" y="214" width="152" height="160" rx="6" fill="none" stroke="${V("obj-pasta-tinta")}" stroke-width="5"/>
      <circle cx="206" cy="220" r="11" fill="${V("obj-pasta")}" stroke="${INK}" stroke-width="4"/></g>` },
    aviao: { vb: [240, 180], svg: () => `
      <path d="M10 80 L230 10 L120 170 Z" fill="${PAPER}" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/><path d="M10 80 L104 104 L120 170" fill="none" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/><path d="M104 104 L230 10" stroke="${INK}" stroke-width="6"/>` },
    selo: { vb: [300, 130], svg: (o = {}) => `
      <rect x="10" y="10" width="280" height="110" rx="18" fill="${PAPER}" stroke="${MOSS}" stroke-width="9"/>
      <text x="150" y="84" text-anchor="middle" font-family="var(--sans)" font-weight="700" font-size="54" letter-spacing="4" fill="${MOSS}">${o.t || "FECHOU"}</text>` },
    cadeira: { vb: [200, 240], svg: () => `
      <rect x="40" y="10" width="120" height="120" rx="20" fill="${SOFT}" stroke="${INK}" stroke-width="5"/><rect x="24" y="120" width="152" height="34" rx="14" fill="${SOFT}" stroke="${INK}" stroke-width="5"/>
      <path d="M44 154 V230 M156 154 V230" stroke="${INK}" stroke-width="8" stroke-linecap="round"/>` },
  };
  window.FIGURAS = F;
})();
