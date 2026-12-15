/* Réplica NATIVA da plataforma Cauly para vídeos de demo.
   Fonte: réplicas source-verified do repositório Cauly Video Studio (referência, não dependência):
   - cabeçalho/navegação: src/projects/patient-registration-walkthrough/PlatformChrome.tsx,
     src/projects/cauly-university-roadshow/TourChrome.tsx
   - ficha da paciente e Painel de consulta: src/projects/consultation-transcription-walkthrough/
   Rótulos, ordem e hierarquia seguem essas réplicas. Dados são fictícios.
   Regra: não inventar tela, rótulo ou capacidade. Se o produto mudar, atualize a partir da fonte.
   Viewport nativo: 1600×900 (barra do navegador 36 + cabeçalho 64 + área de trabalho). */
(function () {
  const h = (tag, cls, html, id) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; if (id) e.id = id; return e; };
  // ícones no estilo lucide (traço 1.8)
  const P = {
    back: '<path d="M15 6l-6 6 6 6"/>', fwd: '<path d="M9 6l6 6-6 6"/>', reload: '<path d="M20 12a8 8 0 1 1-2.3-5.6M20 4v5h-5"/>',
    lock: '<rect x="6" y="11" width="12" height="9" rx="2"/><path d="M9 11V8a3 3 0 0 1 6 0v3"/>',
    help: '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6M12 17h.01"/>',
    bell: '<path d="M6 16V11a6 6 0 1 1 12 0v5l1.5 2h-15zM10 20a2 2 0 0 0 4 0"/>',
    down: '<path d="M6 9l6 6 6-6"/>', more: '<circle cx="5" cy="12" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/>',
    play: '<path d="M8 5l11 7-11 7z"/>', mic: '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
    file: '<path d="M7 3h7l4 4v14H7zM10 12h5M10 16h5"/>', grid: '<rect x="4" y="4" width="7" height="7" rx="1"/><rect x="13" y="4" width="7" height="7" rx="1"/><rect x="4" y="13" width="7" height="7" rx="1"/><rect x="13" y="13" width="7" height="7" rx="1"/>',
    flask: '<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3"/>', ruler: '<path d="M4 16L16 4l4 4L8 20zM8 12l2 2M11 9l2 2M14 6l2 2"/>',
    folder: '<path d="M3 7h6l2 2h10v10H3z"/>', cal: '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4"/>',
    clip: '<rect x="6" y="4" width="12" height="17" rx="2"/><path d="M9 4h6v3H9zM9 12h6M9 16h4"/>', hist: '<path d="M3 12a9 9 0 1 0 3-6.7L3 8M3 3v5h5M12 7v5l3 2"/>',
    right: '<path d="M9 6l6 6-6 6"/>', arrow: '<path d="M5 12h14M13 6l6 6-6 6"/>', min: '<path d="M4 14h6v6M20 10h-6V4M14 10l7-7M3 21l7-7"/>',
    x: '<path d="M6 6l12 12M18 6L6 18"/>', check: '<path d="M5 12.5l4.5 4.5L19 7.5"/>', circle: '<circle cx="12" cy="12" r="8"/>',
    spin: '<path d="M12 3a9 9 0 1 0 9 9"/>', refresh: '<path d="M20 11a8 8 0 0 0-14.9-3M4 4v4h4M4 13a8 8 0 0 0 14.9 3M20 20v-4h-4"/>', left: '<path d="M15 6l-6 6 6 6"/>', pin: '<path d="M12 21s7-6 7-11a7 7 0 0 0-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>',
  };
  const ic = (k, s = 16, cls = "i") => `<svg class="${cls}" width="${s}" height="${s}" viewBox="0 0 24 24">${P[k]}</svg>`;

  function app(D, base) {
    const W = h("div", "win", null, "win");
    // barra do navegador
    W.appendChild(h("div", "browser", `<span class="bnav">${ic("back", 13)}${ic("fwd", 13)}${ic("reload", 13)}</span><span class="addr">${ic("lock", 10)}app.cauly.co/pacientes</span><span class="btitle">Cauly</span>`));
    // cabeçalho nativo: logo · navegação no topo · ajuda/notificações/conta
    const head = h("div", "hdr", null, "hdr");
    head.innerHTML = `<div class="brand"><img src="${base}brand/logo/cauly-logo-mark.png" alt=""><span>Cauly</span></div>
      <nav>${["Início", "Atendimento", "Agenda", "Pacientes", "Planner"].map((l) => `<span class="${l === "Pacientes" ? "on" : ""}">${l}</span>`).join("")}</nav>
      <div class="hright">${ic("help", 18)}${ic("bell", 18)}<span class="acct">${D.nutri.initials}</span></div>`;
    W.appendChild(head);

    // área de trabalho da paciente
    const wk = h("div", "wk", null, "wk");
    const p = D.patient;
    wk.appendChild(h("div", "pcard layer3", `${ic("down", 16)}<div class="av">${p.initials}</div>
      <div class="pinfo"><div class="pname">${p.name}</div><div class="pmeta">${p.meta}</div></div>
      <div class="pbtns"><span class="btn">Portal <i class="dot"></i></span><span class="btn primary" id="btn-start">${ic("play", 13)}Iniciar consulta</span>${ic("more", 19)}</div>`, "pcard"));
    wk.appendChild(h("div", "tabs layer3", [["Visão Geral", "grid"], ["Prescrições", "file"], ["Exames", "flask"], ["Antropometria", "ruler"], ["Arquivos", "folder"]]
      .map(([l, k], i) => `<span class="${i === 0 ? "on" : ""}">${ic(k, 14)}${l}</span>`).join(""), "tabs"));
    const grid = h("div", "grid layer3", null, "grid");
    grid.innerHTML = `
      <section class="card" id="c-next"><header>${ic("cal", 18)}Próximas Consultas</header>
        <div class="next" id="next-item"><div class="day"><b>${D.today.day}</b><small>${D.today.month}</small></div><div><div class="nt">${D.today.time}</div><div class="nm">${ic("pin", 12)}Presencial</div></div></div>
        <div class="empty" id="next-empty">Nenhuma consulta agendada</div></section>
      <section class="card" id="c-forms"><header>${ic("clip", 18)}<div class="hh"><div>Formulários preenchidos</div><small>${D.forms.length} respostas recebidas</small></div><span class="link">Enviar novo</span></header>
        ${D.forms.map((f) => `<div class="frow"><div><div class="fn">${f[0]}</div><small>${f[1]}</small></div>${ic("right", 16)}</div>`).join("")}</section>
      <section class="card wide" id="c-hist"><header>${ic("hist", 18)}<span class="hh">Consultas Anteriores</span><span class="link muted">Ver todas ${ic("arrow", 13)}</span></header>
        <div class="hrow new" id="hist-new"><div class="hic">${ic("file", 18)}</div><div><div class="hd">${D.today.label} <small>· Presencial</small></div><small>Sem resumo disponível</small></div></div>
        ${D.history.map((r) => `<div class="hrow"><div class="hic">${ic("file", 18)}</div><div><div class="hd">${r[0]} <small>· ${r[1]}</small></div><small>${r[2]}</small></div></div>`).join("")}</section>`;
    wk.appendChild(grid);
    W.appendChild(wk);

    // Resumo clínico (painel à esquerda, 300 px; réplica de ClinicalContextPanel.tsx do estúdio)
    const sec = (list) => list.map((s) => `<section class="csec"><h3>${s.title}</h3>${s.entries.every((e) => !e.label) ? `<p>${s.entries.map((e) => e.text).join(" ")}</p>` : `<ul>${s.entries.map((e) => `<li data-key="${e.key || ""}"><b>${e.label}: </b><span>${e.text}</span></li>`).join("")}</ul>`}</section>`).join("");
    const ctx = h("aside", "ctx layer3", null, "ctx");
    ctx.innerHTML = `<header><span class="ch">${ic("left", 16)}<h2>Resumo clínico</h2></span><span class="cbtn" id="btn-ctx">${ic("refresh", 16)}<span class="tip" id="ctx-tip">Atualizar contexto</span></span></header>
      <div class="cbody" id="ctx-body"><div id="ctx-saved">${sec(D.context.before)}</div>
        <div id="ctx-skel">${[0, 1, 2].map((i) => `<div class="sk"><i style="width:${i === 1 ? 130 : 110}px;height:18px;margin-bottom:12px"></i><i style="width:100%"></i><i style="width:92%"></i><i style="width:80%"></i></div>`).join("")}</div>
        <div id="ctx-new">${sec(D.context.after)}</div>
        <footer id="ctx-gen">Gerado há 1 dia</footer></div>`;
    W.appendChild(ctx);

    // Painel de consulta (300 px nativos, abre à direita e empurra a área de trabalho)
    const panel = h("aside", "cpanel layer3", null, "cpanel");
    panel.innerHTML = `
      <header><div class="ph"><h2>Painel de consulta</h2><span>${ic("min", 16)}<span id="p-close">${ic("x", 16)}</span></span></div>
        <div class="ps"><span>${p.first}, ${D.today.label} ${D.today.time}</span><span class="rec" id="p-rec"><i></i>gravando</span></div></header>
      <div class="pctl" id="p-ctl"><div class="wave" id="p-wave">${Array.from({ length: 24 }, () => "<i></i>").join("")}</div><span class="timer" id="p-timer">0:00</span><span class="pbtn" id="btn-rec">${ic("mic", 16)}<span>Gravar</span></span>
        <div class="done" id="p-done"><div><div class="dt">Consulta finalizada</div><small>${D.today.label} ${D.today.time}</small></div><div class="dr"><small>Duração</small><b id="p-dur">30:00</b></div></div></div>
      <nav class="ptabs" id="p-tabs"><span id="tab-notes">${ic("file", 14)}Notas</span><span id="tab-trans">${ic("mic", 14)}Transcrição</span></nav>
      <div class="pbody" id="p-body">
        <div id="v-start" class="vstart">${ic("spin", 16, "i spinner")}<span>Preparando sessão de transcrição</span></div>
        <div id="v-notes" class="vnotes">Digite aqui as notas da consulta</div>
        <div id="v-trans" class="vtrans">${D.transcript.map((l, i) => `<div class="seg" id="seg-${i}"><div class="sp">${l.speaker}</div><div class="st">${l.time}</div><p></p></div>`).join("")}</div>
        <div id="v-save" class="vsave">${["Salvando transcrição", "Analisando notas", "Gerando resumo da consulta"].map((s, i) => `<div class="step" id="step-${i}"><span class="si">${ic("spin", 16, "i spinner")}${ic("check", 16, "i ok")}${ic("circle", 16, "i wait")}</span><span>${s}</span></div>`).join("")}</div>
      </div>`;
    W.appendChild(panel);
    return W;
  }

  function cursor() {
    return h("div", "cursor", `<svg width="24" height="30" viewBox="0 0 24 30"><path d="M2 2L2 24L8.5 18.5L13 28L17 26L12.5 17L21 16Z"/></svg><div class="ring"></div>`, "cursor");
  }
  window.UI = { app, cursor };
})();
