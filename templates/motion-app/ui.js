/* Kit de UI da plataforma Cauly — RECONSTRUÇÃO para storyboard.
   Assim que o time exportar componentes reais (Figma/código) ou screenshots, substitua
   estas funções mantendo os mesmos ids (o motion depende deles, não da aparência).
   Tamanho da "tela": 1600×1000 (desktop). */
(function () {
  const h = (tag, cls, html, attrs) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; if (attrs) for (const k in attrs) e.setAttribute(k, attrs[k]); return e; };

  const ICON = {
    agenda: '<path d="M4 6h16v14H4zM4 10h16M8 3v4M16 3v4"/>',
    pacientes: '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
    planos: '<path d="M6 3h9l3 3v15H6zM9 11h6M9 15h6"/>',
    financeiro: '<path d="M4 7h16v10H4z"/><circle cx="12" cy="12" r="2.5"/>',
    mensagens: '<path d="M4 5h16v11H8l-4 4z"/>',
    search: '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4-4"/>',
    check: '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
  };
  const icon = (k, cls = "ic") => `<svg class="${cls}" viewBox="0 0 24 24">${ICON[k]}</svg>`;

  function app(D) {
    const screen = h("div", "app", null, { id: "app" });
    // sidebar
    const side = h("div", "side", null, { id: "side" });
    side.appendChild(h("div", "side-logo", '<span class="logo-type">Cauly</span>'));
    [["agenda", "Agenda"], ["pacientes", "Pacientes"], ["planos", "Planos"], ["financeiro", "Financeiro"], ["mensagens", "Mensagens"]].forEach(([k, l]) =>
      side.appendChild(h("div", "nav" + (k === "pacientes" ? " on" : ""), `${icon(k)}<span>${l}</span>`)));
    screen.appendChild(side);
    // topbar
    const top = h("div", "topbar", null, { id: "topbar" });
    top.innerHTML = `<div class="tb-title" id="tb-title">Pacientes</div><div class="tb-search">${icon("search")}<span>Buscar paciente</span></div><div class="avatar">${D.nutri.initials}</div>`;
    screen.appendChild(top);
    // lista
    const list = h("div", "content list", null, { id: "list" });
    D.patients.forEach((p, i) => {
      const c = h("div", "pcard", null, { id: "pcard-" + i });
      c.innerHTML = `<div class="pc-av">${p.name.split(" ").map((x) => x[0]).join("").slice(0, 2)}</div>
        <div class="pc-name">${p.name}</div><div class="pc-meta">${p.meta}</div>
        <div class="pill ${p.ok ? "ok" : ""}">${p.status}</div>`;
      list.appendChild(c);
    });
    screen.appendChild(list);
    // perfil (camadas separáveis para o tilt-3d)
    const P = D.patients[D.focus];
    const prof = h("div", "content profile", null, { id: "profile" });
    prof.innerHTML = `
      <div class="layer-ui pr-head" id="pr-head"><div class="pc-av lg">${P.name.split(" ").map((x) => x[0]).join("").slice(0, 2)}</div>
        <div><div class="pr-name">${P.name}</div><div class="pc-meta">${P.meta}</div></div>
        <div class="tabs"><span class="on">Consulta</span><span>Histórico</span><span>Exames</span></div></div>
      <div class="layer-ui card plan" id="pr-plan"><div class="card-t">Plano alimentar</div>
        ${D.plan.map((m) => `<div class="meal"><span class="mt">${m[0]}</span><span>${m[1]}</span></div>`).join("")}</div>
      <div class="layer-ui card notes" id="pr-notes"><div class="card-t">Prontuário</div>
        <div class="note" id="note-text"></div><div class="caret" id="caret"></div></div>
      <div class="layer-ui card chart" id="pr-chart"><div class="card-t">Evolução <span class="example-inline">Exemplo</span></div>
        <svg viewBox="0 0 520 170" class="spark"><path id="spark-path" d=""/><circle id="spark-dot" r="7"/></svg></div>
      <div class="layer-ui btn-primary" id="btn-finish">Finalizar consulta</div>`;
    screen.appendChild(prof);
    // toast de sucesso
    const toast = h("div", "toast", `<span class="tk">${icon("check")}</span><span>${D.toast}</span>`, { id: "toast" });
    screen.appendChild(toast);
    return screen;
  }

  // linha de evolução (dados ilustrativos → etiqueta "Exemplo")
  function sparkline(svg, values, p) {
    const W = 520, H = 170, pad = 14, mn = Math.min(...values), mx = Math.max(...values);
    const pts = values.map((v, i) => [pad + (i * (W - 2 * pad)) / (values.length - 1), pad + (1 - (v - mn) / (mx - mn || 1)) * (H - 2 * pad)]);
    const path = svg.querySelector("path"), dot = svg.querySelector("circle");
    path.setAttribute("d", "M" + pts.map((q) => q.join(" ")).join(" L"));
    const L = path.getTotalLength(); path.style.strokeDasharray = L; path.style.strokeDashoffset = L * (1 - p);
    const pt = path.getPointAtLength(L * p); dot.setAttribute("cx", pt.x); dot.setAttribute("cy", pt.y); dot.style.opacity = p > 0.02 ? 1 : 0;
  }

  // cursor
  function cursor() {
    const c = h("div", "cursor", `<svg viewBox="0 0 28 28"><path d="M5 3l17 9.5-7.4 1.6L11 21z"/></svg><div class="ring"></div>`, { id: "cursor" });
    return c;
  }

  window.UI = { app, sparkline, cursor, icon };
})();
