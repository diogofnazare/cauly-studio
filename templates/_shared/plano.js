/* Plano alimentar fiel: o documento que a nutri entrega à paciente (PDF), nas cores e fontes da Cauly.
   Função pura de t (seek). Requer engine/runtime.js, brand/tokens.css e templates/_shared/plano.css. Guia: docs/plano-replica.md

   const pl = PL.doc(parent, { x, y, w, h, ico, titulo, paciente, entregue, nutri, crn, resumo: [...], refeicoes: [...], orient, selo, rolar, at });
   pl.el, pl.update(t)
   w       largura na tela (o documento é desenhado em 620 px e escalado)        h   altura visível (o resto rola com `rolar`)
   ico     função (nome) => svg (Lucide do template)                               at  instante em que o documento aparece
   resumo  ["~1.600 kcal", "5 refeições", ...]  (números de exemplo: marcar "example": true no brief)
   refeicoes: [{ h: "07:30", nome: "Café da manhã", ico: "coffee", kcal: "380 kcal", at,
                 itens: [{ a: "Pão francês", q: "50 g", c: "1 unidade", at, hl: [t0, t1], troca: { t, a, q, c }, risca: t }],
                 sub: "<b>Troque o pão por</b> tapioca 40 g ou cuscuz 100 g", subAt,
                 obs: "da consulta: não gosta de pão integral", obsAt }]
   orient  texto das orientações gerais (rodapé) · selo: { t, txt: "Enviado" } · rolar: [{ t, y, dur }] desloca o conteúdo para cima */
(() => {
  const { clamp, lerp, ease } = Cauly;
  const P = (t, a, d = .4) => clamp((t - a) / d, 0, 1);
  const back = x => { const c = 1.70158; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };

  function doc(parent, o) {
    const ico = o.ico || (() => ""), S = (o.w || 620) / 620;
    const D = el("div", "pl-doc"); D.style.left = (o.x || 0) + "px"; D.style.top = (o.y || 0) + "px"; D.style.transform = `scale(${S})`;
    if (o.h) D.style.height = o.h / S + "px";
    const I = el("div", "pl-in"); D.appendChild(I);
    I.appendChild(el("div", "pl-top", `<div><div class="pl-k">${o.kicker || "Plano alimentar"}</div><div class="pl-t">${o.titulo || "Plano alimentar individual"}</div>
      <div class="pl-m">${o.paciente || "Paciente · 34 anos · objetivo: emagrecimento"}<br>${o.entregue || "Entregue em 14/11 · revisão em 30 dias"}</div></div>
      <div class="pl-nu"><b>${o.nutri || "Nutricionista"}</b>${o.crn || "CRN-3 00000"}</div>`));
    if (o.resumo) I.appendChild(el("div", "pl-res", o.resumo.map(r => `<span>${r}</span>`).join("")));
    const R = [];
    for (const r of o.refeicoes || []) {
      const B = el("div", "pl-ref");
      B.appendChild(el("div", "pl-rh", `<span class="hr">${r.h || ""}</span><span class="ic">${ico(r.ico || "utensils")}</span><b>${r.nome}</b><small>${r.kcal || ""}</small>`));
      const its = (r.itens || []).map(it => {
        const cel = (k) => it.troca && it.troca[k] != null ? `<span class="sw"><span class="a">${it[k] || ""}</span><span class="b" style="opacity:0">${it.troca[k]}</span></span>` : (it[k] || "");
        const L = el("div", "pl-row", `<i class="mk" style="transform:scaleX(0)"></i><span>${cel("a")}</span><span class="q">${cel("q")}</span><span class="c">${cel("c")}</span>${it.risca != null ? '<i class="rx"></i>' : ""}`);
        B.appendChild(L); return { L, it, mk: L.querySelector(".mk"), A: [...L.querySelectorAll(".sw .a")], Bs: [...L.querySelectorAll(".sw .b")], rx: L.querySelector(".rx") }; });
      const sub = r.sub ? el("div", "pl-sub", r.sub) : null; if (sub) B.appendChild(sub);
      const obs = r.obs ? el("div", "pl-obs", ico("message-circle") + `<span>${r.obs}</span>`) : null; if (obs) B.appendChild(obs);
      I.appendChild(B); R.push({ B, r, its, sub, obs });
    }
    if (o.orient) I.appendChild(el("div", "pl-ft", o.orient));
    I.appendChild(el("div", "pl-ass", `<div>${o.nutri || "Nutricionista"}</div>`));
    const selo = o.selo ? el("div", "pl-selo", o.selo.txt || "Enviado") : null; if (selo) D.appendChild(selo);
    if (o.h) D.appendChild(el("div", "pl-fade"));
    parent.appendChild(D);
    const ent = (n, t, a, dy = 14) => { const k = P(t, a ?? -1, .35); n.style.opacity = k; n.style.transform = `translateY(${(1 - ease.out(k)) * dy}px)`; };
    return {
      el: D, s: S,
      update(t) {
        for (const { B, r, its, sub, obs } of R) {
          ent(B, t, r.at);
          for (const { L, it, mk, A, Bs, rx } of its) {
            ent(L, t, it.at ?? r.at, 8);
            if (it.hl) { const k = P(t, it.hl[0], .35) * (1 - P(t, it.hl[1] ?? 1e9, .35)); mk.style.transform = `scaleX(${ease.out(k)})`; mk.style.opacity = k ? 1 : 0; }
            if (it.troca) { const k = P(t, it.troca.t, .35); A.forEach(a => { a.style.opacity = 1 - k; a.style.transform = `translateY(${-10 * k}px)`; });
              Bs.forEach(b => { b.style.opacity = k; b.style.transform = `translateY(${10 * (1 - k)}px)`; }); }
            if (rx) rx.style.width = ease.out(P(t, it.risca, .35)) * (L.offsetWidth - 28) + "px";
          }
          if (sub) ent(sub, t, r.subAt ?? r.at, 6);
          if (obs) ent(obs, t, r.obsAt ?? r.at, 6);
        }
        if (o.rolar) { let y = 0; for (const k of o.rolar) { if (t < k.t) break; y = lerp(y, k.y, ease.inOut(P(t, k.t, k.dur || .8))); } I.style.transform = `translateY(${-y}px)`; }
        if (selo) { const k = P(t, o.selo.t, .3); selo.style.opacity = k; selo.style.transform = `rotate(-6deg) scale(${k ? 1.6 - .6 * back(k) : 1.6})`; }
      }
    };
  }
  window.PL = { doc };
})();
