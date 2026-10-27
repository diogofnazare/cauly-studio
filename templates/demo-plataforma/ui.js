/* ============================================================
   Réplica nativa da plataforma Cauly para o demo (tela 1600×860).
   Portada das réplicas source-verified do Cauly Video Studio
   (src/projects/cauly-university-roadshow) e conferida no vídeo
   roadshow v28. Mesmos rótulos, ordem de campos e posições.
   Guia: docs/telas-da-plataforma.md. Funções puras: estado → HTML.
   ============================================================ */
(function () {
  const C = { ink: "#21251F", muted: "#777D72", moss: "#606A57", soft: "#DDE3D7", border: "#E2E5DE", pill: "#EDF0E8", panel: "#F8F9F5", rec: "#A1463C" };
  const W = 1600, H = 860;
  const css = (o) => Object.entries(o).map(([k, v]) => k.replace(/[A-Z]/g, (m) => "-" + m.toLowerCase()) + ":" + (typeof v === "number" && !/opacity|z-index|zIndex|fontWeight|flex|lineHeight/.test(k) ? v + "px" : v)).join(";");
  const pos = (x, y, w, h, extra = {}) => css(Object.assign({ position: "absolute", left: x, top: y }, w != null ? { width: w } : {}, h != null ? { height: h } : {}, extra));
  const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  const I = (n, s = 16, c = "currentColor", sw = 2, st = "") => `<svg class="ic" width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;${st}">${ICONS[n]}</svg>`;
  const BASE = "../../";
  const AV = { "Mariana Alves": "mariana", "Ana Costa": "ana", "Pedro Lima": "pedro", "Luiza Rocha": "luiza", "Bruno Silva": "bruno", "Carla Mendes": "carla", "Ricardo Souza": "ricardo", "Sandra Ferreira": "sandra", "Beatriz Vieira": "beatriz" };
  const Av = (name = "Mariana Alves", s = 38) => `<div style="width:${s}px;height:${s}px;flex-shrink:0;border-radius:50%;overflow:hidden;background:#e4e8df;border:1px solid #dce2d7"><img src="${BASE}assets/demo/av-${AV[name] || "mariana"}.jpg" style="width:100%;height:100%;object-fit:cover;display:block"></div>`;
  const Flex = (inner, st = "") => `<div style="display:flex;align-items:center;gap:10px;${st}">${inner}</div>`;
  const Small = (t, st = "") => `<div style="font-size:12px;color:${C.muted};line-height:1.55;${st}">${t}</div>`;
  const Btn = (t, primary = false, st = "", cls = "") => `<div class="${cls}" style="display:inline-flex;align-items:center;justify-content:center;gap:7px;height:36px;padding:0 13px;border-radius:10px;border:1px solid ${primary ? C.moss : C.border};background:${primary ? C.moss : "#fff"};font-size:13px;font-weight:500;color:${primary ? "#fff" : C.ink};white-space:nowrap;${st}">${t}</div>`;
  const Box = (inner, st = "") => `<div style="border:1px solid ${C.border};border-radius:14px;padding:20px;background:#fff;${st}">${inner}</div>`;
  const Pill = (t, st = "") => `<span style="display:inline-flex;align-items:center;gap:5px;font-size:11px;padding:5px 9px;border-radius:20px;background:${C.pill};color:${C.moss};white-space:nowrap;${st}">${t}</span>`;
  const caret = (on) => (on ? `<span style="display:inline-block;width:0;height:16px;border-right:1.5px solid ${C.moss};margin-left:1px;vertical-align:-2px"></span>` : "");
  const Input = ({ value = "", placeholder = "", label = "", focus = false, st = "", compact = false } = {}) =>
    `<div style="${st}">${label ? Small(label, `margin-bottom:6px;color:${C.ink}`) : ""}<div style="height:${compact ? 32 : 40}px;padding:0 12px;display:flex;align-items:center;border:1px solid ${focus ? C.moss : C.border};box-shadow:${focus ? "0 0 0 3px #606a5718" : "none"};border-radius:9px;font-size:14px;color:${value ? C.ink : C.muted};background:#fff;white-space:nowrap;overflow:hidden">${esc(value || placeholder)}${caret(focus)}</div></div>`;
  const IconBtn = (inner, active = false, st = "") => `<div style="width:32px;height:32px;display:grid;place-items:center;border-radius:8px;background:${active ? C.soft : "transparent"};color:${active ? C.ink : C.muted};${st}">${inner}</div>`;
  const Line = (m = 16) => `<div style="height:1px;background:${C.border};margin:${m}px 0"></div>`;
  // destaque suave (usado para "conferir"/apontar sem inventar UI): anel moss em volta de um elemento
  const hl = (on, r = 10) => (on > 0 ? `box-shadow:0 0 0 ${2 + 2 * on}px rgba(96,106,87,${0.28 * on}), 0 0 0 1px rgba(96,106,87,${0.6 * on});border-radius:${r}px;` : "");

  /* ---------- moldura ---------- */
  const BrowserBar = (addr = "app.cauly.co", business = false) =>
    `<div style="${pos(0, 0, W, 36)};z-index:11;background:#eef0ec;border-bottom:1px solid #dce0d6;display:flex;align-items:center;gap:14px;padding:0 16px;font-size:11px;color:#6f736c">${Flex(I("arrow-left", 13) + I("arrow-right", 13) + I("rotate-cw", 13), "gap:12px")}<div style="height:26px;border-radius:7px;background:#fff;display:flex;align-items:center;gap:8px;padding:0 14px;width:1100px">${I("lock", 10)}${esc(addr)}</div><span>${business ? "Meu Negócio · Cauly" : "Cauly"}</span></div>`;
  const NAV = ["Início", "Atendimento", "Agenda", "Pacientes", "Planner"];
  const AppHeader = (active = "Pacientes", account = 0) =>
    `<div style="${pos(0, 36, W, 64)};z-index:10;border-bottom:1px solid ${C.border};display:flex;align-items:center;justify-content:space-between;padding:0 24px;background:#fff">` +
    Flex(`<img src="${BASE}brand/logo/cauly-logo-mark.png" style="width:22px;height:22px;object-fit:contain"><span style="font-family:var(--serif);font-size:21px;color:#000">Cauly</span>`, "gap:6px") +
    Flex(NAV.map((l) => `<div style="font-size:13.5px;padding:10px 16px;border-radius:8px;color:${active === l ? C.ink : C.muted};background:${active === l ? "#f1f3ee" : "transparent"}">${l}</div>`).join(""), "height:64px;gap:7px") +
    Flex(I("circle-help", 18, C.muted) + I("bell", 18, C.muted) + `<div style="width:31px;height:31px;border-radius:50%;display:grid;place-items:center;background:${C.soft};font-size:11px;${hl(account > 0 ? 0 : 0)}">CM</div>` + I("chevron-down", 13), "gap:12px") +
    `</div>` +
    (account > 0 ? `<div style="${pos(1325, 94, 250)};z-index:30;opacity:${account};transform:translateY(${(1 - account) * -6}px)">${Box(Small("Minha conta", "padding:10px") + `<div style="padding:10px;font-size:13px">Camila Martins${Small("camila@exemplo.com")}</div>` + ["Meu Negócio", "Dados pessoais", "Áreas de trabalho", "Notificações", "Sair"].map((l, i) => `<div style="padding:11px 10px;font-size:13px;background:${i === 0 ? "#f1f3ee" : "transparent"};border-radius:7px">${l}</div>`).join(""), "padding:8px;box-shadow:0 14px 30px #00000018")}</div>` : "");
  const Modal = (inner, { title, subtitle = "", width = 680, top = 185, height = null, op = 1 }) =>
    `<div style="position:absolute;inset:36px 0 0 0;background:rgba(247,248,242,${0.75 * op});backdrop-filter:blur(${2 * op}px);z-index:20"></div>` +
    `<div style="${pos((W - width) / 2, top + (1 - op) * 14, width, height)};z-index:21;opacity:${op};border:1px solid ${C.border};border-radius:14px;background:#fff;box-shadow:0 20px 70px #00000020;overflow:hidden">` +
    `<div style="height:66px;padding:0 22px;border-bottom:1px solid ${C.border};display:flex;align-items:center;justify-content:space-between"><div><b style="font-family:var(--serif);font-weight:400;font-size:24px;color:#000">${title}</b>${subtitle ? Small(subtitle) : ""}</div>${I("x", 18, C.muted)}</div><div style="padding:24px;position:relative">${inner}</div></div>`;
  const Toast = (title, detail = "", op = 1) =>
    `<div style="${pos(1215, 748 + (1 - op) * 16, 365)};z-index:35;opacity:${op}">${Box(Flex(I("check", 18, C.moss) + `<div><b style="font-size:13px">${title}</b>${detail ? Small(detail) : ""}</div>`), "padding:16px;box-shadow:0 10px 35px #00000015")}</div>`;

  /* ---------- dados fictícios ---------- */
  const P = { fullName: "Mariana Alves", preferredName: "Mariana", birthDate: "07/05/2002", cpf: "111.444.777-35", email: "mariana@exemplo.com", phone: "+55 (11) 99999-0124", sex: "Feminino" };
  const MSG = {
    hello: "Oi, Camila! Vim pelo Instagram e queria saber mais sobre o seu atendimento.",
    request: "Para seu cadastro, envie:\nNome e preferência, e-mail e telefone\nNascimento, sexo biológico e CPF.",
    reply: `Claro! Seguem meus dados:\nNome: ${P.fullName}\nPode me chamar de ${P.preferredName}.\nE-mail: ${P.email}\nTelefone: ${P.phone}\nNascimento: ${P.birthDate}\nSexo biológico: ${P.sex}\nCPF: ${P.cpf}`,
    booking: "Quero marcar minha primeira consulta no dia 6 de outubro, às 10h. Pode ser online?",
    offer: "Sim, Mariana! Confirmado para 6 de outubro, às 10h, online.",
    thanks: "Obrigada, Camila!",
    exam: "Mariana, antes da consulta, pode me enviar seus exames mais recentes em PDF?",
    examReply: "Claro! Seguem meus exames mais recentes.",
  };
  const EXAM = { name: "Exames_Mariana.pdf", pages: 2, size: "76 KB" };

  /* ---------- 1. WhatsApp + painel da Cauly ---------- */
  const CONTACTS = [["Mariana Alves", "", ""], ["Ana Costa", "Obrigada pelo retorno!", "09:08"], ["Pedro Lima", "Até a próxima consulta.", "08:52"], ["Luiza Rocha", "Recebi meu plano.", "08:41"], ["Bruno Silva", "Confirmado para amanhã.", "Ontem"], ["Carla Mendes", "Já respondi o formulário.", "Ontem"], ["Ricardo Souza", "Pode ser às 14h?", "Ontem"], ["Sandra Ferreira", "Enviei meus exames.", "Ontem"], ["Beatriz Vieira", "Obrigada, Camila!", "Segunda"]];
  const WA_LOGO = `<svg width="29" height="29" viewBox="0 0 32 32"><circle cx="16" cy="16" r="15" fill="#25D366"/><path d="M16 7.2a8.8 8.8 0 0 0-7.6 13.2L7.2 24.8l4.5-1.2A8.8 8.8 0 1 0 16 7.2z" fill="#fff"/><path d="M12.6 11.6c.2-.4.4-.4.7-.4h.5c.2 0 .4 0 .6.5l.8 1.9c.1.2.1.4 0 .6l-.5.7c-.1.2-.2.3 0 .6.6 1 1.4 1.8 2.4 2.4.3.2.5.1.6 0l.7-.8c.2-.2.4-.2.6-.1l1.8.9c.3.1.4.2.4.4 0 .5-.2 1.3-.9 1.7-.6.4-1.5.6-3-.1a10 10 0 0 1-4.5-4.2c-.7-1.4-.6-2.4-.2-3.1z" fill="#25D366"/></svg>`;
  const WaRail = (taskMode = false) =>
    `<aside style="${pos(0, 0, 76, 760)};background:#f0f2f5;border-right:1px solid #e0e3e5">` +
    `<div style="${pos(23, 20, 30, 30)};border-radius:50%;background:${C.soft};display:grid;place-items:center;font-size:10px">CM</div>` +
    `<div style="${pos(22, 82, 32)};display:flex;align-items:center;flex-direction:column;gap:16px">${IconBtn(I("message-circle", 21), !taskMode)}${IconBtn(I("phone", 21))}${IconBtn(I("video", 21))}${IconBtn(I("list-checks", 20), taskMode)}${IconBtn(I("columns-3", 20))}</div>` +
    `<div style="position:absolute;left:22px;bottom:20px;width:32px;display:flex;align-items:center;flex-direction:column;gap:16px">${IconBtn(`<img src="${BASE}brand/logo/cauly-logo-mark.png" style="width:24px;height:24px;object-fit:contain">`)}${IconBtn(I("settings", 20))}</div></aside>`;

  // altura estimada de uma bolha (para rolar a conversa de forma determinística)
  function bubbleH(m, width) {
    const maxW = Math.min(m.sent ? 450 : 500, width - 80) - 32;
    const cols = Math.max(10, Math.floor(maxW / 8.1));
    const lines = m.text.split("\n").reduce((s, l) => s + Math.max(1, Math.ceil(l.length / cols)), 0);
    return 12 + lines * 24 + 9 + 20 + (m.pdf ? 82 : 0) + 12;
  }
  function Bubble(m, width, p, mark) {
    const textHtml = m.text.split("\n").map((l, i) => {
      const on = mark && mark.line === i ? mark.on : 0;
      return `<div style="${on ? `background:rgba(96,106,87,${0.16 * on});border-radius:4px;box-shadow:0 0 0 3px rgba(96,106,87,${0.16 * on})` : ""}">${esc(l) || "&nbsp;"}</div>`;
    }).join("");
    const pdf = m.pdf ? `<div style="margin-top:12px;padding:12px;border-radius:8px;background:#f1f3f0;display:flex;align-items:center;gap:12px;min-width:290px;${m.pdfHide ? `opacity:${1 - m.pdfHide}` : ""}">${I("file-text", 30, C.moss, 1.6)}<div style="flex:1"><b style="font-size:14px">${EXAM.name}</b>${Small(`${EXAM.pages} páginas · ${EXAM.size} · PDF`, "margin-top:3px")}</div><div style="width:30px;height:30px;border:1px solid #cbd2c6;border-radius:50%;display:grid;place-items:center">${m.downloaded ? I("check", 16, C.moss) : I("download", 17)}</div></div>` : "";
    return `<div style="display:flex;justify-content:${m.sent ? "flex-end" : "flex-start"};margin-bottom:12px;opacity:${p};transform:translateY(${(1 - p) * 10}px) scale(${0.97 + 0.03 * p});transform-origin:${m.sent ? "right" : "left"} bottom">` +
      `<div style="max-width:${m.sent ? 450 : 500}px;padding:12px 16px 9px;border-radius:${m.sent ? "10px 0 10px 10px" : "0 10px 10px 10px"};background:${m.sent ? "#d9fdd3" : "#fff"};box-shadow:0 1px 2px #00000012;font-size:16px;line-height:24px">${textHtml}${pdf}` +
      `<div style="font-size:10px;color:${C.muted};text-align:right;margin-top:4px;display:flex;justify-content:flex-end;align-items:center;gap:4px">${m.time}${m.sent ? I("check-check", 13, "#53bdeb") : ""}</div></div></div>`;
  }
  function Composer(draft, focused, width) {
    const lines = draft ? draft.split("\n").reduce((s, l) => s + Math.max(1, Math.ceil(l.length / Math.floor((width - 240) / 8))), 0) : 1;
    const vis = Math.min(4, lines), hgt = Math.max(68, vis * 22 + 48), scroll = Math.max(0, lines - vis) * 22;
    return { h: hgt, html: `<div style="position:absolute;bottom:0;left:0;right:0;height:${hgt}px;padding:12px 16px;background:#f0f2f5;display:flex;gap:12px;align-items:flex-end">` +
      `<div style="height:44px;width:112px;display:flex;align-items:center;gap:8px;flex-shrink:0">${IconBtn(I("plus", 23))}${IconBtn(I("smile", 21))}${IconBtn(I("calendar-days", 20))}</div>` +
      `<div style="flex:1;min-width:0;background:#fff;padding:12px 16px;border-radius:9px;font-size:14px;line-height:22px;color:${draft ? "#111b21" : "#89908b"};box-shadow:${focused ? "inset 0 0 0 1px #d3ddd0" : "none"}"><div style="height:${vis * 22}px;overflow:hidden"><div style="white-space:pre-wrap;overflow-wrap:anywhere;transform:translateY(${-scroll}px)">${esc(draft || "Digite uma mensagem")}${caret(focused)}</div></div></div>` +
      `<div style="height:44px;width:32px;display:flex;align-items:center;flex-shrink:0">${IconBtn(draft ? I("send-horizontal", 21, "#546b50") : I("mic", 20))}</div></div>` };
  }
  // Painel da Cauly à direita: "unregistered" | "form" | "linked"
  function RegForm(f) {
    const Field = (y, label, placeholder, value, focus, mark) => `<div style="${pos(24, y, 413, 60)}"><div style="font-size:14px;line-height:16px;margin-bottom:4px">${label}</div><div style="height:40px;padding:0 12px;border:1px solid ${focus ? C.moss : C.border};border-radius:7px;background:#fff;display:flex;align-items:center;font-size:15px;color:${value ? C.ink : C.muted};box-shadow:${focus ? "0 0 0 3px #606a5714" : "none"};white-space:nowrap">${esc(value || placeholder)}${caret(focus)}</div></div>`;
    const v = f.values, fo = f.focus;
    return `<div style="position:relative;width:461px;height:760px;background:#fff">` +
      `<div style="${pos(24, 16, 110, 20)};display:flex;align-items:center;gap:7px;font-size:13px;color:${C.muted}">${I("arrow-left", 16)}Voltar</div>` +
      `<div style="${pos(24, 48, 413, 28)};font-size:23px;line-height:28px">Novo Paciente</div>` +
      Small("Preencha os dados abaixo para cadastrar um novo paciente", pos(24, 84, 413, 18) + ";line-height:18px") +
      `<div style="${pos(24, 110, 413, 20)};font-size:16px;line-height:20px">Informações Pessoais</div>` +
      Field(138, "Nome Completo *", "Digite o nome completo do paciente", v.fullName, fo === "fullName") +
      Field(210, "Nome de preferência", "Nome pelo qual deseja ser chamado(a)", v.preferredName, fo === "preferredName") +
      Field(282, "E-mail", "exemplo@email.com", v.email, fo === "email") +
      Field(354, "Telefone *", "+55 (00) 00000-0000", v.phone, fo === "phone") +
      Field(426, "Data de Nascimento", "DD/MM/YYYY", v.birthDate, fo === "birthDate") +
      `<div style="${pos(24, 498, 413, 60)}"><div style="font-size:14px;line-height:16px;margin-bottom:4px">Sexo Biológico</div><div style="height:40px;padding:0 12px;display:flex;align-items:center;justify-content:space-between;border:1px solid ${f.sexOpen ? C.moss : C.border};border-radius:7px;font-size:15px;color:${v.sex ? C.ink : C.muted}">${v.sex || "Selecione o sexo biológico"}${I("chevron-down", 15)}</div>` +
      (f.sexOpen ? `<div style="${pos(0, 64, 413, 94)};padding:4px;z-index:5;background:#fff;border:1px solid ${C.border};border-radius:7px;box-shadow:0 8px 20px #00000016">${["Masculino", "Feminino", "Outro"].map((x) => `<div style="height:28px;padding:5px 10px;font-size:14px;border-radius:4px;background:${x === "Feminino" && f.sexHover ? C.pill : "transparent"}">${x}</div>`).join("")}</div>` : "") + `</div>` +
      `<div style="${pos(24, 578, 413, 24)};display:flex;align-items:center;justify-content:space-between"><span style="font-size:13px">Paciente estrangeiro (sem CPF)</span><div style="width:34px;height:19px;border-radius:20px;background:#e2e6dc;padding:2px"><div style="width:15px;height:15px;border-radius:50%;background:#fff"></div></div></div>` +
      Field(620, "CPF", "000.000.000-00", v.cpf, fo === "cpf") +
      `<div style="${pos(24, 708, 413, 40)}">${Btn(f.saving ? "Cadastrando..." : "Cadastrar Paciente", true, "width:413px;height:40px;font-size:14px;border-radius:7px")}</div></div>`;
  }
  function WaPanel(s) {
    if (s.panel === "form") return RegForm(s.form);
    if (s.panel === "linked")
      return `<div style="padding:28px">${Flex(Flex(Av("Mariana Alves", 48) + `<div><b style="font-size:18px">Mariana Alves</b>${Small("24 anos")}</div>`) + I("ellipsis-vertical", 17), "justify-content:space-between")}${Line()}` +
        Flex(`<span style="transform:scale(${1 + 0.12 * (s.linkPop || 0)});transform-origin:left center;display:inline-block">${Pill("Paciente vinculado")}</span>` + I("check", 16, C.moss), "justify-content:space-between") +
        Small("Telefone", "margin-top:24px") + `<div style="font-size:14px;margin-top:5px">${P.phone}</div>` + Small("E-mail", "margin-top:18px") + `<div style="font-size:14px;margin-top:5px">${P.email}</div>` + Line() +
        Small(`<b style="color:${C.ink}">Última consulta:</b> Nenhuma`, "font-size:13px") +
        `<div style="margin-top:10px;font-size:13px;color:${C.muted};padding:4px 6px;margin-left:-6px;${hl(s.nextHl || 0, 6)}"><b style="color:${C.ink}">Próxima consulta:</b> ${s.scheduled ? "6 out. 2026 às 10:00" : "Nenhuma"}</div>` +
        (s.justLinked ? `<div style="margin-top:28px;padding-top:18px;border-top:1px solid ${C.border};display:flex;gap:8px;font-size:13px;color:${C.moss};opacity:${s.justLinked}">${I("check", 16)}Paciente cadastrado com sucesso!</div>` : "") + `</div>`;
    return `<div style="padding:92px 44px 0;text-align:center"><div style="font-size:18px;font-weight:500;margin-bottom:8px">Paciente não cadastrado</div>${Small("Este contato não está cadastrado no sistema.", "font-size:14px")}${Btn(I("user-plus", 16) + "Cadastrar Paciente", true, "width:100%;margin-top:24px")}${Btn("Vincular paciente existente", false, "width:100%;margin-top:10px")}</div>`;
  }
  /* s: { msgs:[{text,sent,time,p,pdf,downloaded}], draft, focused, panelP, panel, form, scheduled, taskMode, latest:[time,text], mark } */
  function WhatsApp(s) {
    const pp = s.panelP || 0, chatW = 1142 - 461 * pp;
    const comp = Composer(s.draft || "", !!s.focused, chatW);
    const viewH = 760 - 64 - comp.h;
    let content = 18 + 34;
    s.msgs.forEach((m) => (content += bubbleH(m, chatW) * m.p));
    const off = Math.max(0, content - viewH + 6);
    const latest = s.latest || ["", ""];
    return `<div style="${pos(0, 100, W, 760)};background:#f6f5f0;overflow:hidden">` + WaRail(s.taskMode) +
      `<section style="${pos(76, 0, 382, 760)};background:#fff;border-right:1px solid #dce0dd;overflow:hidden">${Flex(Flex(WA_LOGO + `<span style="font-size:24px">WhatsApp</span>`) + I("ellipsis-vertical", 20), "height:68px;padding:0 18px;justify-content:space-between")}<div style="padding:0 16px">${Input({ placeholder: "Pesquisar ou começar uma nova conversa" })}${Flex(Pill("Tudo") + Pill("Não lidas", "background:#f3f4f2;color:#6e756b") + Pill("Favoritas", "background:#f3f4f2;color:#6e756b"), "height:48px;gap:8px")}</div>` +
      CONTACTS.map(([n, msg, tm], i) => `<div style="height:67px;padding:10px 17px;display:flex;align-items:center;gap:11px;background:${i === 0 ? "#f0f2f5" : "#fff"};border-bottom:1px solid #f2f4f2">${Av(n, 43)}<div style="flex:1;min-width:0">${Flex(`<b style="font-size:14px">${n}</b>` + Small(i === 0 ? latest[0] : tm, "font-size:9.5px"), "justify-content:space-between;gap:3px")}${Small(esc(i === 0 ? latest[1] : msg), "font-size:11.5px;margin-top:4px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis")}</div></div>`).join("") + `</section>` +
      `<section style="${pos(458, 0, chatW, 760)};overflow:hidden;background:#efeae2">${Flex(Flex(Av("Mariana Alves", 40) + `<div><b style="font-size:16px">Mariana Alves</b>${Small("online")}</div>`) + Flex(I("search", 19) + I("ellipsis-vertical", 20)), "height:64px;padding:0 20px;background:#f0f2f5;justify-content:space-between")}` +
      `<div style="position:absolute;top:64px;bottom:${comp.h}px;left:0;right:0;overflow:hidden"><div style="padding:18px 26px;transform:translateY(${-off}px)"><div style="text-align:center;margin-bottom:18px"><span style="font-size:10px;padding:5px 12px;background:#ffffffc4;border-radius:7px;color:#6b716c">HOJE</span></div>` +
      s.msgs.filter((m) => m.p > 0).map((m, i) => Bubble(m, chatW, m.p, s.mark && s.mark.msg === m.id ? s.mark : null)).join("") + `</div></div>${comp.html}</section>` +
      (pp < 1 ? `<div style="${pos(1562, 386, 38, 42)};background:#e9ede3;border:1px solid ${C.border};border-radius:8px 0 0 8px;display:grid;place-items:center;opacity:${1 - pp}">${I("panel-right-open", 18)}</div>` : "") +
      (pp > 0 ? `<aside style="${pos(1139 + 461 * (1 - pp), 0, 461, 760)};background:#fff;border-left:1px solid ${C.border};overflow:hidden">${WaPanel(s)}</aside>` : "") +
      `</div>`;
  }
  // Calendário (Agendar Consulta) e Nova Consulta
  function ScheduleModal(st) {
    if (st.step === "month") {
      const cells = Array.from({ length: 35 }, (_, i) => { const d = i - 3; const on = d === 6; return `<div style="height:54px;border-top:1px solid ${C.border};display:grid;place-items:center;color:${d < 1 || d > 31 ? "#c4c8bf" : C.ink};background:${on ? (st.dayHl ? C.soft : "#eef1e8") : "transparent"};border-radius:${on ? 8 : 0}px">${d < 1 ? 30 + d : d > 31 ? d - 31 : d}</div>`; }).join("");
      return Modal(Flex(Pill(Av("Mariana Alves", 20) + "Mariana Alves"), "justify-content:center;margin-bottom:22px") + Flex(`<span style="font-size:13px">Visualização:</span>` + ["Mês", "Semana", "Dia"].map((t, i) => Btn(t, i === 0, "height:30px;font-size:12px;border-radius:20px")).join(""), "margin-bottom:18px") +
        Box(Flex(Btn("Hoje", false, "height:30px") + `<b style="font-size:16px">outubro de 2026</b>` + Flex(I("chevron-left", 16) + I("chevron-right", 16)), "justify-content:space-between;margin-bottom:25px") + `<div style="display:grid;grid-template-columns:repeat(7,1fr);text-align:center;font-size:12px">${["Dom", "Seg", "Ter", "Qua", "Qui", "Sex", "Sáb"].map((d) => `<div style="color:${C.muted};padding-bottom:14px">${d}</div>`).join("")}${cells}</div>`, "padding:18px"),
        { title: "Agendar Consulta", subtitle: "Agendar uma consulta com Mariana Alves", width: 720, top: 143, op: st.op });
    }
    const hh = st.hour10 ? "10" : "09", fim = st.hour10 ? "11" : "10";
    return Modal(Input({ label: "Paciente", value: "Mariana Alves" }) + Input({ label: "Data", value: "06/10/2026", st: "margin-top:18px" }) +
      `<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:18px"><div style="position:relative">${Small("Início", `color:${C.ink};margin-bottom:6px`)}${Flex(Btn(hh + I("chevron-down", 12), false, "width:73px;justify-content:space-between;" + (st.hourOpen ? `border-color:${C.moss}` : "")) + "<b>:</b>" + Btn("00" + I("chevron-down", 12), false, "width:73px;justify-content:space-between"), "gap:5px")}` +
      (st.hourOpen ? `<div style="position:absolute;top:66px;left:0;width:93px;z-index:30">${Box(["08", "09", "10", "11"].map((h) => `<div style="height:28px;padding:6px 12px;font-size:13px;background:${h === "10" ? "#edf0e7" : "transparent"};border-radius:5px">${h}</div>`).join(""), "padding:5px;box-shadow:0 12px 20px #00000020")}</div>` : "") +
      `</div><div>${Small("Fim", `color:${C.ink};margin-bottom:6px`)}${Flex(Btn(fim + I("chevron-down", 12), false, "width:73px;justify-content:space-between") + "<b>:</b>" + Btn("00" + I("chevron-down", 12), false, "width:73px;justify-content:space-between"), "gap:5px")}</div></div>` +
      Input({ label: "Local", value: "Online", st: "margin-top:18px" }) + Input({ label: "Observações", placeholder: "Observações sobre a consulta...", st: "margin-top:18px" }) +
      Flex(Btn("Cancelar", false, "border-radius:20px") + Btn(st.saving ? "Salvando..." : "Salvar", true, "border-radius:20px"), "justify-content:flex-end;margin-top:24px"),
      { title: "Nova Consulta", subtitle: "ter., 6 de out. 2026 às 10:00", width: 512, top: 132, op: st.op });
  }
  function TasksDrawer(st) {
    const x = -454 * (1 - st.p);
    const card = (title, detail, i) => Box(Flex(`<div style="width:15px;height:15px;border:1px solid #bfc7b7;border-radius:4px;margin-top:3px;flex-shrink:0"></div><div><b style="font-size:13px;line-height:1.5">${title}</b>${Small(detail, "font-size:11px;margin-top:7px")}</div>`, "align-items:flex-start;gap:9px") +
      Flex(Av("Mariana Alves", 27) + `<b style="font-size:12px">Mariana Alves</b>`, `margin-top:15px;padding-top:12px;border-top:1px solid ${C.border}`) +
      `<div style="display:grid;grid-template-columns:1.2fr 1fr;gap:8px;margin-top:13px"><div>${Small("RESPONSÁVEL", "font-size:9px")}${Small("Camila Martins", `font-size:11px;color:${C.ink};margin-top:5px`)}</div><div>${Small("PRAZO", "font-size:9px")}${Small("06/10/2026", `font-size:11px;color:${C.ink};margin-top:5px`)}</div></div>` +
      Flex(Small("Tipo: Pré-consulta", "font-size:10px") + I("trash-2", 12, C.muted), "justify-content:space-between;margin-top:12px"), `padding:13px;margin-bottom:10px;border-radius:13px;${hl(st.hl[i] || 0, 13)}`);
    const chip = (t, on) => Pill(t, `font-size:11px;padding:5px 8px;background:${on ? C.ink : "#f0f2eb"};color:${on ? "#fff" : C.ink}`);
    return `<div style="${pos(530, 100, 1070, 760)};background:rgba(28,36,27,${0.1 * st.p});z-index:40"></div>` +
      `<div style="${pos(76 + x, 100, 454, 760)};background:#fff;border-right:1px solid ${C.border};box-shadow:10px 0 28px #00000018;z-index:41">` +
      Flex(`<b style="font-size:22px">Gerenciar Tarefas</b>` + I("x", 17), `padding:18px 24px;border-bottom:1px solid ${C.border};justify-content:space-between`) +
      `<div style="padding:14px 24px;border-bottom:1px solid ${C.border}">${Flex(I("chevron-down", 14) + "Filtros", "font-size:13px;font-weight:600;margin-bottom:12px")}${Small("RESPONSÁVEL", "font-size:10px;letter-spacing:.6px")}${Flex(["Todos", "Não atribuído", "Camila Martins"].map((t, i) => chip(t, st.assigned ? i === 2 : i === 0)).join(""), "gap:5px;margin-top:7px;flex-wrap:wrap")}${Small("JORNADA", "font-size:10px;letter-spacing:.6px;margin-top:12px")}${Flex(chip("Todas", true) + Pill("Primeira consulta", "font-size:11px"), "margin-top:7px;gap:5px")}${Small("2 tarefas", `border-top:1px solid ${C.border};padding-top:9px;margin-top:12px;font-size:12px`)}</div>` +
      `<div style="padding:14px">${card("Enviar resultados dos exames", "Enviar o PDF antes da primeira consulta.", 0)}${card("Realizar pagamento", "Confirmar o pagamento da consulta.", 1)}</div></div>`;
  }

  /* ---------- 2. Início ---------- */
  const Home = (s = {}) =>
    `<div style="${pos(0, 100, W, 760)};background:#f5f6f2"></div><div style="${pos(350, 148, 900)};padding:0 24px"><div style="text-align:center">${Small("SEGUNDA-FEIRA, 5 DE OUTUBRO", "font-size:11px;letter-spacing:1px")}<div style="font-family:var(--serif);font-size:44px;line-height:1.06;margin:12px 0 28px">Bom dia, Camila.</div></div>` +
    Box(`<div style="font-size:15px;color:${C.muted}">Pergunte qualquer coisa ou peça ajuda ao Cauly...</div>` + Flex(Flex(I("plus", 16) + `<span style="font-size:11px;color:${C.muted}">Ferramentas</span>`) + IconBtn(I("arrow-up", 17), true), "justify-content:space-between;margin-top:55px"), "height:146px;padding:20px;border-radius:18px") +
    Flex(["Quais são minhas próximas consultas?", "Quais tarefas precisam da minha atenção?"].map((t) => Pill(t, `background:#fff;color:${C.muted};border:1px solid ${C.border};font-size:12.5px;padding:7px 14px`)).join(""), "justify-content:center;gap:8px;margin-top:14px") +
    Flex(Small("RESUMO DO DIA", "font-size:10px;letter-spacing:1.2px") + `<div style="height:1px;background:${C.border};flex:1"></div>`, "margin:32px 0 16px") +
    `<div style="display:grid;grid-template-columns:1.15fr 1fr;gap:16px">` +
    Box(Flex(`<b style="font-size:14px">Próximas consultas</b>` + I("chevron-right", 15, C.muted), "justify-content:space-between;margin-bottom:18px") + Flex(`<div style="width:44px;text-align:center"><b style="font-size:14px">10h00</b>${Small("6 out.")}</div>` + Av("Mariana Alves", 36) + `<div><b style="font-size:14px">Mariana Alves</b>${Small("Online")}</div>` + I("chevron-right", 16, C.ink, 2, "margin-left:auto"), `padding:14px 8px;margin:0 -8px;${hl(s.hlA || 0, 10)}`), "padding:18px") +
    Box(`<b style="font-size:14px">Pendências</b>` + Flex(`<div style="width:28px;height:28px;border-radius:7px;background:${C.soft};display:grid;place-items:center">${I("list-checks", 15, C.moss)}</div><span style="font-size:13px;flex:1">2 tarefas pendentes</span>` + I("chevron-right", 15, C.muted), `margin-top:24px;padding:8px;margin-left:-8px;margin-right:-8px;${hl(s.hlB || 0, 10)}`), "padding:18px") + `</div></div>`;

  /* ---------- 3. Ficha do paciente ---------- */
  const examData = () => window.DEMO_EXAMS || [];
  const examSummary = () => { const m = Object.fromEntries(examData().map((x) => [x.id, x])); if (!m.glucose) return []; const f = (id, lab) => `${lab || m[id].name}: ${m[id].value} ${m[id].unit}`; return [f("glucose", "Glicemia") + " · " + f("hemoglobin", "Hb"), f("creatinine"), f("ferritin") + " · " + f("vitamin-d", "Vit. D"), f("b12")]; };
  const UPDATED = [["Hábitos", "Pula o café da manhã; fome à noite. Sono: 6h. Água: cerca de 1L/dia."], ["Preferências", "Refeições práticas; levar café e almoço. Musculação 3x/semana; busca melhorar a força."], ["Tolerância alimentar", "Desconforto abdominal com leite, a investigar."], ["Alergias", "Amendoim: relata coceira e inchaço nos lábios."], ["Logística", "Geladeira e micro-ondas disponíveis no trabalho."]];
  /* s: { state:'empty'|'initial'|'updated', loading, reveal(0..1), hl:{title:on}, refreshHl } */
  function ClinicalSidebar(s) {
    const st = s.state || "empty", rv = s.reveal == null ? 1 : s.reveal;
    let body;
    if (st === "empty") body = `<div style="margin-top:105px;text-align:center">${I("file-text", 26, C.muted, 1.6)}<p style="font-size:13px;color:${C.muted}">Nenhum contexto clínico gerado ainda</p>${Btn(s.loading ? "Gerando..." : "Gerar Contexto", true)}</div>`;
    else if (s.loading) body = Small("Atualizando contexto...", "margin-top:80px;text-align:center");
    else {
      const up = st === "updated";
      const secs = up ? UPDATED : [["Pré-atendimento", "Cadastro e primeira consulta combinados pelo WhatsApp."], ["Exames recebidos", "PDF enviado pela paciente; 20 biomarcadores extraídos."]];
      const n = secs.length + 2;
      const op = (i) => Math.max(0, Math.min(1, rv * (n + 1) - i));
      body = `<div style="opacity:${op(0)}"><div style="font-size:15px;line-height:1.45;margin:${up ? "0 0 8px" : "0 0 15px"};font-weight:600">${up ? "Contexto após a consulta" : "Contexto do paciente"}</div><p style="margin:0;color:${C.muted}">${up ? "Mariana Alves, 24 anos. Estuda, trabalha e treina." : "Mariana Alves, 24 anos. Primeira consulta agendada. Exames recebidos e revisados."}</p></div>` +
        secs.map(([t, x], i) => `<div style="margin-top:${up ? 6 : 18}px;opacity:${op(i + 1)};transform:translateY(${(1 - op(i + 1)) * 8}px);padding:2px 4px;margin-left:-4px;margin-right:-4px;${s.hl && s.hl[t] ? `background:rgba(221,227,215,${s.hl[t]});border-radius:6px` : ""}"><b style="font-size:14px">${t}</b><p style="margin:${up ? "3px 0 0" : "6px 0 0"};color:${C.muted}">${x}</p></div>`).join("") +
        `<div style="margin-top:${up ? 8 : 18}px;opacity:${op(secs.length + 1)}"><b style="font-size:14px">Exames revisados</b>${Small(`20 ${up ? "biomarcadores revisados" : "biomarcadores · síntese dos resultados"}`, "margin-top:3px;margin-bottom:7px")}${examSummary().map((t) => `<p style="margin:3px 0 0;color:${C.muted};font-size:12px;line-height:1.5;white-space:nowrap">${t}</p>`).join("")}</div>` +
        (up ? Small("Consulta de 40 minutos · transcrição salva", `margin-top:10px;opacity:${op(n)}`) : `<div style="opacity:${op(n)}">${Line()}${Small("Gerado agora")}</div>`);
    }
    return `<aside style="${pos(0, 100, 300, 760)};border-right:1px solid ${C.border};background:#fff;z-index:2">` + Flex(`<b style="font-family:var(--serif);font-weight:400;font-size:22px">Resumo clínico</b>` + Flex(IconBtn(I("refresh-cw", 15), !!s.refreshHl) + IconBtn(I("chevron-left", 16)), "gap:1px"), `height:61px;padding:0 16px;justify-content:space-between;border-bottom:1px solid ${C.border}`) +
      `<div style="padding:20px;font-size:${st === "updated" ? 13 : 14}px;line-height:${st === "updated" ? 1.45 : 1.6}">${body}</div></aside>`;
  }
  const TABS = [["Visão Geral", "layout-dashboard"], ["Prescrições", "utensils"], ["Diário", "book-open"], ["Exames", "flask-conical"], ["Antropometria", "ruler"], ["Arquivos", "folder"]];
  const area = (rec) => ({ x: 344, w: rec ? 912 : 1216 });
  function PatientTop(tab = "Visão Geral", rec = false, started = false, startHl = 0) {
    const { x, w } = area(rec);
    return `<div style="${pos(x, 120, w, 76)};border:1px solid ${C.border};border-radius:14px;background:#fff;padding:14px 18px">${Flex(Flex(I("chevron-down", 14, C.muted) + Av("Mariana Alves", 44) + `<div><b style="font-size:18px">Mariana Alves</b>${Small("24 anos", "font-size:14px")}</div>`) + Flex(Btn(`Portal <span style="width:5px;height:5px;border-radius:50%;background:#6a8c5c"></span>`) + (!started ? Btn(I("play", 13) + "Iniciar consulta", true, hl(startHl, 10)) : "") + I("ellipsis", 19, C.muted)), "justify-content:space-between")}</div>` +
      `<div style="${pos(x, 216, w, 38)};display:flex;justify-content:center;gap:6px">${TABS.map(([n, ic]) => `<div style="height:34px;display:flex;align-items:center;gap:6px;padding:0 13px;font-size:13px;border-radius:20px;background:${n === tab ? C.moss : "#fff"};border:1px solid ${n === tab ? C.moss : C.border};color:${n === tab ? "#fff" : C.muted}">${I(ic, 14)}${n}</div>`).join("")}</div>`;
  }
  function Overview(rec = false, finished = false, cardHl = 0) {
    const { x, w } = area(rec);
    return `<div style="${pos(x, 276, w)}"><div style="display:grid;grid-template-columns:1.1fr 1fr;gap:16px">` +
      Box(Flex(`<b style="font-size:16px">${finished ? "Consultas anteriores" : "Próxima consulta"}</b>` + I("calendar-days", 18, C.muted), "justify-content:space-between") + `<div style="margin-top:26px">${Small("TERÇA-FEIRA")}<div style="font-family:var(--serif);font-size:30px;margin:7px 0">6 de outubro</div>${Pill("10:00")}</div>${Line()}${Small(finished ? "Consulta finalizada" : "Primeira consulta")}<div style="font-size:14px;line-height:1.75;margin-top:10px">${finished ? "Rotina, preferências e alergias registradas na consulta." : "Mariana Alves"}</div>${Flex(Btn(finished ? "Visualizar consulta" : "Ver detalhes"), "margin-top:23px;justify-content:flex-end")}`, `min-height:340px;padding:22px;${hl(cardHl, 14)}`) +
      Box(Flex(`<b style="font-size:16px">Formulários preenchidos</b>` + I("file-text", 17, C.muted), "justify-content:space-between") + Small("1 resposta enviada pela paciente", "margin-top:8px") + Box(Flex(`<div><b style="font-size:14px">Pré-consulta</b>${Small("5 out. 2026 · 09:30", "margin-top:5px")}</div>` + I("chevron-down", 16, C.muted), "justify-content:space-between"), "padding:15px 14px;margin-top:24px;background:#f8f9f5") + Flex(Btn(I("plus", 14) + "Enviar novo"), "justify-content:flex-end;margin-top:40px"), "min-height:340px;padding:22px") +
      `</div>` + Box(Flex(`<b style="font-size:16px">Análise evolutiva</b>` + Btn("Ver antropometria"), "justify-content:space-between") + Small("Acompanhe a evolução dos dados antropométricos ao longo do atendimento.", "margin-top:28px") + `<div style="margin-top:20px;height:35px;border-bottom:1px solid ${C.border}"></div>`, "margin-top:20px;min-height:175px") + `</div>`;
  }

  /* ---------- 4. Exames ---------- */
  function MarkerTable(kind, offset, rowHl) {
    const grid = "2fr 1.3fr 1.1fr 1.05fr 28px", rowH = 46, viewH = kind === "review" ? 276 : 276, ms = examData();
    const max = ms.length * rowH - viewH, o = Math.min(max, Math.max(0, offset));
    return `<div style="border:1px solid ${C.border};border-radius:10px;overflow:hidden;position:relative"><div style="display:grid;grid-template-columns:${grid};height:40px;align-items:center;padding:0 16px;font-size:11px;color:${C.muted};background:#f8f9f5"><span>BIOMARCADOR</span><span>${kind === "saved" ? "06 OUT. 2026" : "RESULTADO"}</span><span>REFERÊNCIA</span><span>STATUS</span><span></span></div>` +
      `<div style="height:${viewH}px;overflow:hidden;position:relative"><div style="transform:translateY(${-o}px)">` +
      ms.map((m, i) => `<div style="display:grid;grid-template-columns:${grid};align-items:center;height:${rowH}px;padding:0 16px;font-size:14px;border-bottom:1px solid ${C.border};${rowHl === i ? "background:#f3f5ef" : ""}"><span style="font-weight:500;padding-right:12px">${m.name}</span><span style="font-weight:600">${m.value} <span style="font-size:12px;color:${C.muted};font-weight:400">${m.unit}</span></span><span style="font-size:13px;color:${C.muted}">${m.reference}</span><span>${Pill(m.reviewStatus, m.reviewStatus === "Normal" ? "" : `background:#f3f4f1;color:${C.muted}`)}</span>${I("pencil", 13, C.muted)}</div>`).join("") +
      `</div><div style="position:absolute;right:3px;top:5px;bottom:5px;width:4px;background:#edf0e9;border-radius:4px"><div style="position:absolute;top:${(o / Math.max(1, max)) * (viewH - 10 - (viewH * viewH) / (ms.length * rowH))}px;height:${(viewH * viewH) / (ms.length * rowH)}px;width:4px;border-radius:4px;background:#a7ae9f"></div></div></div></div>`;
  }
  /* s: { phase:'intro'|'empty'|'menu'|'picker'|'queue'|'processing'|'review'|'saved', pick, prog, scroll, rowHl, toast, modalOp, pdfIn } */
  function Exams(s) {
    const ph = s.phase;
    let main = `<div style="${pos(344, 276, 1216)}">` + Flex(`<div><div style="font-family:var(--serif);font-size:30px">Exames clínicos</div>${Small("Resultados laboratoriais e arquivos enviados", "margin-top:7px")}</div>` + (ph === "saved" ? Btn(I("plus", 14) + "Adicionar") : ""), "justify-content:space-between;margin-bottom:24px");
    if (ph === "intro") main += `<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px">${[["Resultados laboratoriais", "Acompanhe os biomarcadores da paciente.", "flask-conical"], ["Arquivos enviados", "Consulte os PDFs e laudos originais.", "folder"]].map(([t, d, ic]) => Box(I(ic, 25, C.moss) + `<div style="font-size:20px;margin:15px 0 6px">${t}</div>` + Small(d), "padding:25px;min-height:145px")).join("")}</div>`;
    else if (ph === "saved") main += Flex(Flex(`<b style="font-size:16px">Resultados laboratoriais</b>` + Small("20 biomarcadores")) + Flex(Pill("Tabela") + Small("Gráfico")), "justify-content:space-between;margin-bottom:18px") + MarkerTable("saved", s.scroll || 0) + Box(Flex(Flex(I("file-text", 23, C.moss) + `<div><b style="font-size:14px">${EXAM.name}</b>${Small(`6 out. 2026 · ${EXAM.size} · 20 biomarcadores revisados`)}</div>`) + Btn(I("download", 14) + "Baixar"), "justify-content:space-between"), "margin-top:20px;padding:17px");
    else main += Box(I("flask-conical", 28, C.muted, 2, "margin-top:54px") + `<div style="font-size:20px;margin:14px 0 10px">Nenhum resultado cadastrado</div>` + Small("Adicione um exame para começar o histórico da paciente.") + `<div style="${pos(500, 235)}">${Btn(I("plus", 14) + "Adicionar exame" + I("chevron-down", 13), true)}</div>` +
      (ph === "menu" ? `<div style="${pos(500, 277, 210)};z-index:17;text-align:left">${Box(`<div style="padding:10px 12px;font-size:14px;background:${s.menuHl ? "#edf0e8" : "transparent"};border-radius:6px">${Flex(I("upload", 16) + "Enviar PDF")}</div><div style="padding:10px 12px;font-size:14px">Entrada manual</div>`, "padding:6px;box-shadow:0 10px 25px #00000020")}</div>` : ""), "height:320px;padding:24px;text-align:center;position:relative");
    main += `</div>`;
    let over = "";
    if (ph === "picker") over = `<div style="position:absolute;inset:36px 0 0 0;background:#00000020;z-index:20"></div><div style="${pos(400, 170, 800, 510)};z-index:21;border:1px solid ${C.border};border-radius:9px;background:#fff;box-shadow:0 20px 65px #00000035;overflow:hidden">` +
      Flex(`<span style="font-size:13px">Abrir</span>` + I("x", 16), `padding:14px 18px;justify-content:space-between;border-bottom:1px solid ${C.border}`) + Flex(`<span style="font-size:13px;flex:1">Downloads</span>` + I("search", 16), "padding:14px 18px;background:#f6f7f5") +
      `<div style="display:flex;height:288px"><div style="width:165px;padding:22px;border-right:1px solid ${C.border};font-size:13px;color:${C.muted};line-height:2.8">Início<br>Área de Trabalho<br><b style="color:${C.ink}">Downloads</b><br>Documentos</div><div style="padding:22px;flex:1">${Small("Nome", "margin-bottom:18px")}<div style="opacity:${s.pdfIn == null ? 1 : s.pdfIn}">${Flex(I("file-text", 25, C.moss, 1.6) + `<div><b style="font-size:14px">${EXAM.name}</b>${Small("Documento PDF · " + EXAM.size)}</div>`, `padding:12px;background:${s.pick ? "#e8eee2" : "#f5f6f3"};border-radius:5px;border:1px solid #dbe2d5`)}</div></div></div>` +
      `<div style="padding:18px 22px;border-top:1px solid ${C.border}">${Flex(Small("Nome do arquivo:", "width:105px") + `<div style="flex:1;border:1px solid #cad0c5;border-radius:4px;padding:7px 10px;font-size:13px;height:32px">${s.pick ? EXAM.name : ""}</div>`)}${Flex(Btn("Abrir", true) + Btn("Cancelar"), "margin-top:15px;justify-content:flex-end")}</div></div>`;
    if (ph === "queue" || ph === "processing" || ph === "review") {
      const steps = Flex(["Fila", "Processando", "Revisão IA"].map((x, i) => Pill(x, `background:${(ph === "queue" ? i === 0 : ph === "processing" ? i === 1 : i === 2) ? C.soft : "#f4f5f0"};color:${C.ink}`)).join(""), "justify-content:flex-end;margin-bottom:18px");
      let inner = steps;
      if (ph === "queue") inner += Small("ARQUIVOS PARA ENVIAR · 1", "letter-spacing:1px;font-size:11px") + Box(Flex(I("file-text", 25, C.moss, 1.6) + `<div style="flex:1"><b style="font-size:16px">${EXAM.name}</b>${Small(EXAM.size + " · PDF")}</div>` + I("check", 18)), "margin-top:14px;padding:20px") + Flex(Btn("Adicionar PDFs") + Btn("Processar", true), "justify-content:space-between;margin-top:24px");
      else if (ph === "processing") inner += `<div style="padding:35px 20px 48px;text-align:center">${I("file-text", 34, C.moss, 1.6)}<div style="font-size:26px;margin:18px 0 8px">Lendo seus exames...</div>${Small("Extraindo biomarcadores do PDF. Isso pode levar alguns segundos.")}<div style="height:5px;background:${C.border};border-radius:9px;margin:28px 45px 18px;overflow:hidden"><div style="height:5px;width:${(s.prog || 0) * 100}%;background:${C.moss}"></div></div><b style="font-size:15px">${EXAM.name}</b></div>`;
      else inner += `<div style="font-size:25px;margin:0 0 8px">Revise antes de salvar</div>` + Small("20 biomarcadores extraídos. Confira os itens sinalizados antes de confirmar.", "margin-bottom:20px") + MarkerTable("review", s.scroll || 0, s.rowHl) + Flex(Small("Confirme para atualizar os resultados laboratoriais.") + Flex(Btn("Descartar") + Btn("Confirmar e salvar 20", true, hl(s.confirmHl || 0, 10))), "justify-content:space-between;margin-top:25px");
      over = Modal(inner, { title: "Enviar exame", width: ph === "review" ? 1024 : 896, top: ph === "review" ? 112 : 184, op: s.modalOp == null ? 1 : s.modalOp });
    }
    return main + over + (s.toast ? Toast("Exames salvos", "20 biomarcadores adicionados ao histórico", s.toast) : "");
  }

  /* ---------- 5. Painel de consulta ---------- */
  const SEGS = [["Camila", "Mariana, como é sua rotina e o café da manhã?", 0], ["Mariana", "Estudo de manhã e trabalho à tarde. Faço musculação 3 vezes por semana e quero ganhar força. Pulo o café e chego com muita fome à noite.", 4], ["Camila", "E o sono? Quanto de água você bebe por dia?", 480], ["Mariana", "Durmo umas seis horas. De água, acho que um litro.", 484], ["Camila", "Você tem alguma alergia ou reação a alimentos?", 1500], ["Mariana", "Amendoim já me deu coceira e inchaço nos lábios. Leite me dá desconforto na barriga.", 1505], ["Camila", "No trabalho, consegue guardar e esquentar sua comida?", 2350], ["Mariana", "Tenho geladeira e micro-ondas. Prefiro refeições práticas e posso levar café da manhã e almoço.", 2354]];
  const stamp = (s) => `${String(Math.floor(s / 60)).padStart(2, "0")}:${String(Math.floor(s % 60)).padStart(2, "0")}`;
  /* s: { slide(0..1), rec, transcript, segP:[0..1 per seg], secs, processing, finished, wave(t), fast } */
  function RecordingPanel(s) {
    const notes = !s.transcript, x = 1300 + 300 * (1 - (s.slide == null ? 1 : s.slide));
    const segH = (txt) => 18 + 9 + Math.ceil(txt.length / 34) * 25.2 + 22;
    let total = 0; const shown = SEGS.map((g, i) => ({ g, p: (s.segP || [])[i] || 0 })).filter((x) => x.p > 0);
    shown.forEach((x, i) => (total += segH(x.g[1]) * (i === shown.length - 1 ? Math.min(1, x.p * 1.4) : 1)));
    const scroll = Math.max(0, total - 380);
    const recording = s.rec && !s.finished;
    return `<aside style="${pos(x, 100, 300, 760)};background:#fff;border-left:1px solid ${C.border};padding:16px;z-index:3">` +
      Flex(`<b>${s.finished ? "Consulta finalizada" : "Mariana Alves"}</b>` + I("ellipsis", 18), "justify-content:space-between;font-size:14px") + Small("6 out. 2026 · 10:00", "margin-top:8px") +
      Flex(Flex(I("mic", 15, recording ? C.rec : C.muted) + `<span style="font-size:${s.finished ? 12 : 15}px;font-variant-numeric:tabular-nums;font-weight:500">${s.finished ? "Duração · " : ""}${stamp(s.secs || 0)}</span>`, "gap:6px") + (!s.finished ? Btn((s.rec ? I("square", 10) : I("mic", 12)) + " " + (s.processing ? "Finalizando..." : s.rec ? "Finalizar" : "Gravar"), true, "height:30px;padding:0 11px;font-size:12px") : ""), "margin-top:20px;justify-content:space-between") +
      `<div style="height:28px;display:flex;align-items:center;gap:3px;margin-top:18px">${Array.from({ length: 44 }, (_, i) => `<div style="width:3px;height:${recording ? 5 + Math.abs(Math.sin((s.wave || 0) * 3.9 + i * 0.5)) * 20 : 3}px;border-radius:3px;background:${C.moss};opacity:${0.5 + (i % 3) * 0.12}"></div>`).join("")}</div>` +
      Flex(`<span style="color:${notes ? C.ink : C.muted};font-weight:${notes ? 600 : 400}">Notas</span><span style="color:${!notes ? C.ink : C.muted};font-weight:${!notes ? 600 : 400}">Transcrição</span>`, `margin:22px 0 19px;border-bottom:1px solid ${C.border};padding-bottom:12px;gap:24px;font-size:13px`) +
      (notes ? Input({ placeholder: "Adicione suas notas da consulta", st: "height:270px" }) :
        `<div style="height:450px;overflow:hidden;position:relative"><div style="transform:translateY(${-scroll}px)">` + shown.map(({ g, p }) => `<div style="height:${segH(g[1])}px;opacity:${Math.min(1, p * 4)}">${Flex(`<b style="font-size:12px">${g[0]}</b>` + Small(stamp(g[2]), "font-size:10px"), "justify-content:space-between")}<p style="font-size:14px;line-height:25.2px;margin:9px 0 22px">${esc(g[1].slice(0, Math.floor(g[1].length * Math.min(1, p))))}</p></div>`).join("") + `</div></div>` +
        (s.processing ? Box(Small("Salvando transcrição..."), "padding:12px;margin-top:13px;background:#f8f9f5") : s.finished ? Box(Flex(I("check", 15, C.moss) + `<b style="font-size:12px">Consulta finalizada</b>`) + Small("Transcrição salva no prontuário", "margin-top:6px"), "padding:12px;margin-top:13px;background:#f8f9f5") : "")) + `</aside>`;
  }

  /* ---------- 6. Prescrições ---------- */
  const PrescriptionHub = (active = false, s = {}) =>
    `<div style="${pos(344, 278, 1216)}">` + Flex(Flex(["Plano alimentar", "Fórmulas", "Suplementos", "Orientações"].map((t, i) => Pill(t, `background:${i === 0 ? C.soft : "#fff"};border:1px solid ${C.border};font-size:12px`)).join(""), "gap:8px") + Flex(Btn(I("calculator", 14) + "Cálculo energético", false, hl(s.calcHl || 0, 10)) + Btn(I("plus", 14) + "Nova prescrição", true)), "justify-content:space-between;margin-bottom:22px") +
    Box(Flex(`<div><b style="font-size:17px">Plano alimentar inicial</b>${Small("6 out. 2026 · Mariana Alves", "margin-top:7px")}</div>` + Flex(`<span style="transform:scale(${1 + 0.15 * (s.activePop || 0)});display:inline-block">${Pill(active ? "Ativo" : "Rascunho")}</span>` + Btn("Editar", false, hl(s.editHl || 0, 10)) + Btn("Ativar", true, hl(s.ativarHl || 0, 10))), "justify-content:space-between") + Line() + Flex(Pill(I("utensils", 13) + "Plano alimentar") + Pill(I("pill", 13) + "Suplementos")), "padding:22px") + `</div>`;
  const fmt = (n, d = 0) => Number(n).toLocaleString("pt-BR", { maximumFractionDigits: d, minimumFractionDigits: 0 });
  /* s: { op, protoOpen, mifflin, factorOpen, factor155, rollA(0..1), rollB(0..1), metaPop } */
  function EnergyModal(s) {
    const lerp = (a, b, p) => a + (b - a) * p;
    const tmb = Math.round(lerp(1441, 1370, s.rollA || 0));
    const get = Math.round(lerp(lerp(1729, 1644, s.rollA || 0), 2124, s.rollB || 0));
    const sec = (n, t) => Flex(Pill(n) + `<b style="font-size:14px">${t}</b>`, "margin-bottom:15px");
    return Modal(`<div style="display:grid;grid-template-columns:1fr 264px;gap:24px"><div style="overflow:visible;position:relative">` +
      sec("01", "Paciente e antropometria") + Flex(Input({ label: "Perfil do paciente", value: "Adulto", st: "flex:1.6" }) + Input({ label: "Sexo", value: "Feminino", st: "flex:1" })) +
      Flex([["Idade", "24"], ["Altura cm", "165"], ["Peso kg", "62"], ["MLG kg", ""]].map(([l, v]) => Input({ label: l, value: v, st: "flex:1" })).join(""), "margin-top:14px") + Line() +
      sec("02", "Gasto energético") + Input({ label: "Protocolo", value: s.mifflin ? "Mifflin-St Jeor (1990)" : "Harris-Benedict (1919)", focus: !!s.protoOpen }) +
      Input({ label: "Fator de atividade", value: s.factor155 ? "1,55 — Moderadamente ativo" : "1,20 — Sedentário", focus: !!s.factorOpen, st: "margin-top:14px" }) + Small("TMB × atividade = GET", "margin-top:12px") + Line() +
      Flex(Pill("03") + `<b style="font-size:14px">Adicionais energéticos</b>`) + Small("Nenhum adicional aplicado", "margin-top:12px") +
      (s.protoOpen ? `<div style="${pos(0, 322, 535)};z-index:30">${Box(["Harris-Benedict (1919)", "Mifflin-St Jeor (1990)", "Cunningham (1980)"].map((t, i) => `<div style="font-size:13px;padding:10px 12px;border-radius:6px;background:${i === 1 && s.protoHover ? "#edf0e6" : "transparent"}">${t}</div>`).join(""), "padding:6px;box-shadow:0 10px 30px #00000020")}</div>` : "") +
      (s.factorOpen ? `<div style="${pos(0, 400, 535)};z-index:30">${Box(["1,20 — Sedentário", "1,375 — Levemente ativo", "1,55 — Moderadamente ativo", "1,725 — Muito ativo"].map((t, i) => `<div style="font-size:13px;padding:10px 12px;border-radius:6px;background:${i === 2 && s.factorHover ? "#edf0e6" : "transparent"}">${t}</div>`).join(""), "padding:6px;box-shadow:0 10px 30px #00000020")}</div>` : "") +
      `</div>` + Box(Small("TAXA METABÓLICA BASAL", "font-size:10px;letter-spacing:1px") + `<div style="font-family:var(--serif);font-size:31px;margin:9px 0">${fmt(tmb)} <span style="font-size:13px">kcal</span></div>` + Line() + Small("GASTO ENERGÉTICO TOTAL", "font-size:10px;letter-spacing:1px") + `<div style="font-family:var(--serif);font-size:31px;margin:9px 0">${fmt(get)} <span style="font-size:13px">kcal</span></div>` +
        `<div style="background:${C.ink};color:#fff;padding:15px;border-radius:9px;margin-top:20px;transform:scale(${1 + 0.05 * (s.metaPop || 0)})">${Small("META CALÓRICA DO PLANO", "color:#d4d9ce;font-size:10px")}<div style="font-family:var(--serif);font-size:30px;margin-top:8px">${fmt(get)} <span style="font-size:12px">kcal</span></div>${Small("manutenção do GET", "color:#d4d9ce;margin-top:7px")}</div>` +
        Small("Distribuição", "margin-top:19px") + [["Proteína", "20%"], ["Carboidrato", "50%"], ["Lipídeo", "30%"]].map(([t, v]) => Flex(`<span>${t}</span><b>${v}</b>`, "font-size:11px;justify-content:space-between;margin-top:12px")).join(""), "padding:18px;background:#f7f8f3;border-radius:10px") + `</div>` +
      Flex(Btn("Reiniciar") + Small("Fórmula, fatores e fontes ficam registrados na prescrição.") + Btn("Salvar", true), `justify-content:space-between;border-top:1px solid ${C.border};padding-top:20px;margin-top:10px`),
      { title: "Cálculo energético", subtitle: "Mariana Alves · Manual", width: 940, top: 120, op: s.op == null ? 1 : s.op });
  }
  const EditorHeader = (supl = false, saved = false) => `<div style="${pos(300, 100, 1300, 58)};padding:0 24px;background:#fff;border-bottom:1px solid ${C.border};display:flex;align-items:center;justify-content:space-between">${Flex(Btn(I("arrow-left", 14) + "Voltar", false, `border-color:transparent;height:32px;color:${C.muted}`) + `<div style="height:20px;width:1px;background:${C.border}"></div><b style="font-family:var(--serif);font-weight:400;font-size:22px">${supl ? "Suplementos" : "Plano alimentar"}</b>`)}${Flex(Small(saved ? "Salvo agora" : "Pronto") + IconBtn(I("history", 17)) + IconBtn(I("star", 17)) + IconBtn(I("file-down", 17)), "gap:12px")}</div>`;
  // coluna esquerda estreita da ficha (contexto) enquanto o editor está aberto
  const SideStub = () => `<aside style="${pos(0, 100, 300, 760)};border-right:1px solid ${C.border};background:#fff">${Flex(`<b style="font-family:var(--serif);font-weight:400;font-size:22px">Resumo clínico</b>` + Flex(IconBtn(I("refresh-cw", 15)) + IconBtn(I("chevron-left", 16)), "gap:1px"), `height:61px;padding:0 16px;justify-content:space-between;border-bottom:1px solid ${C.border}`)}<div style="padding:20px;font-size:13px;line-height:1.45">${UPDATED.map(([t, x]) => `<div style="margin-top:6px"><b>${t}</b><p style="margin:3px 0 0;color:${C.muted}">${x}</p></div>`).join("")}</div></aside>`;
  const FOODS = [["Pão integral", "2", "Fatia", "50", "127", "1 fatia (25 g)", "25", "64"], ["Ovo de galinha, cozido", "2", "Unidade", "100", "146", "1 unidade (50 g)", "50", "73"], ["Mamão, papaia, cru", "1", "Fatia", "100", "40", "1 fatia (100 g)", "100", "40"]];
  const MACRO = [[4.7, 24.95, 1.85], [13.3, 0.6, 9.5], [0.5, 10.4, 0.1]];
  /* s: { rows:[0..3 inserted], qty:[bool], query, searchOpen, idx, qtyFocus, modelOpen, modelLoading } */
  function MealEditor(s) {
    const rows = FOODS.slice(0, s.rows || 0);
    const fac = rows.map((_, i) => (s.qty[i] ? 1 : 0.5));
    const kcal = rows.reduce((a, r, i) => a + (s.qty[i] ? +r[4] : +r[7]), 0);
    const mac = [0, 1, 2].map((k) => rows.reduce((a, r, i) => a + MACRO[i][k] * fac[i] * (i === 2 ? 1 / 0.5 * 0.5 : 1), 0));
    const m = (v) => v.toLocaleString("pt-BR", { maximumFractionDigits: 1 }) + " g";
    return `<div style="${pos(394, 188, 1108)};display:grid;grid-template-columns:minmax(0,820px) 264px;gap:24px"><div>` +
      `<div style="border:1px solid ${C.border};border-radius:16px;background:#fff">${Flex(Flex(I("grip-vertical", 17, C.muted) + `<b style="font-size:17px">Café da manhã</b>`) + Flex(Btn(I("clock", 13) + "07:00", false, "height:32px;font-size:12px") + IconBtn(I("chevron-down", 16))), `padding:12px 16px;justify-content:space-between;border-bottom:1px solid ${C.border}`)}` +
      Flex(Flex(I("copy", 14, C.muted) + I("star", 14, C.muted) + I("trash-2", 14, C.muted)) + Flex(Pill("Alimentos") + Small("Texto") + Btn("Tabelas", false, "height:28px;font-size:11px")), `padding:10px 20px;justify-content:space-between;border-bottom:1px solid ${C.border}`) +
      `<div style="padding:0 20px 18px">${Flex(`<span style="width:300px">Alimento</span><span style="width:73px">Qtd.</span><span style="width:140px">Medida</span><span style="width:65px">Peso</span><span>kcal</span>`, `font-size:11px;color:${C.muted};height:42px;gap:0`)}` +
      rows.map((r, i) => Flex(`<span style="width:300px;font-weight:500">${r[0]}${Small("TACO", "font-size:10px")}</span>` + Input({ value: s.qty[i] ? r[1] : "1", focus: s.qtyFocus === i, st: "width:61px;margin-right:12px", compact: true }) + Btn(r[2] + I("chevron-down", 12), false, "width:140px;height:34px;justify-content:space-between;font-size:12px") + `<span style="width:65px;font-size:12px;margin-left:10px">${s.qty[i] ? r[3] : r[6]} g</span><span style="font-size:12px">${s.qty[i] ? r[4] : r[7]}</span>`, `height:58px;border-top:1px solid ${C.border};font-size:13px;gap:0`)).join("") +
      `<div style="position:relative;margin-top:12px">${Input({ placeholder: "Buscar alimento...", value: s.query || "", focus: !!s.query })}` +
      (s.searchOpen ? `<div style="position:absolute;left:0;right:0;top:44px;z-index:15">${Box(Flex(`<div><b style="font-size:14px">${FOODS[s.idx][0]}</b>${Small("TACO · " + FOODS[s.idx][5], "margin-top:5px")}</div>` + I("plus", 17, C.moss), "padding:13px 10px;justify-content:space-between;background:#f2f4ed;border-radius:8px"), "padding:8px;box-shadow:0 12px 35px #00000020")}</div>` : "") +
      `</div>${Small("Adicionar observações da refeição", "margin-top:15px")}</div></div>${Flex(Btn(I("plus", 15) + "Adicionar refeição"), "justify-content:center;margin-top:30px")}</div>` +
      Box(`<b style="font-size:15px">Resumo nutricional</b>` + Small("Café da manhã", "margin-top:20px") + `<div style="font-family:var(--serif);font-size:36px;margin-top:8px;color:${C.moss}">${Math.round(kcal)} <span style="font-size:14px">kcal</span></div>` + Line() + [["Proteínas", mac[0]], ["Carboidratos", mac[1]], ["Lipídeos", mac[2]]].map(([t, v]) => Flex(`<span style="color:${C.muted}">${t}</span><b>${m(v)}</b>`, "justify-content:space-between;font-size:12px;margin-top:20px")).join("") + Line() + Small("Meta do plano: 2.124 kcal", "font-size:11px"), "padding:18px;height:365px;background:#f8f9f5") + `</div>` +
      (s.modelOpen ? Modal(Flex(Btn("Planos", true) + Btn("Refeições favoritas"), `border-bottom:1px solid ${C.border};padding-bottom:18px`) + `<div style="font-size:18px;margin:22px 0 15px;font-weight:600">Modelos de planos</div>` + Input({ placeholder: "Buscar modelos de planos..." }) +
        Box(Flex((s.modelLoading ? I("loader-circle", 21, C.moss, 2, `transform:rotate(${s.spin || 0}deg)`) : I("star", 21, C.moss)) + `<div><b style="font-size:16px">Rotina prática: almoço, lanche e jantar</b>${Small("Refeições para levar ao trabalho e organizar o fim do dia.", "margin-top:9px")}${Small("3 refeições · " + fmt(window.DEMO_PLAN ? window.DEMO_PLAN.totals.kcal - window.DEMO_PLAN.meals[0].totals.kcal : 1810) + " kcal", "margin-top:9px")}</div>`, "align-items:flex-start"), `padding:18px;margin-top:20px;background:#fafbf8;${hl(s.modelHl || 0, 14)}`), { title: "Modelos de planejamento", width: 672, top: 170, op: s.modelOp == null ? 1 : s.modelOp }) : "");
  }
  function CompletePlan(scroll) {
    const plan = window.DEMO_PLAN; if (!plan) return "";
    const food = (id) => plan.foods.find((f) => f.id === id);
    return `<div style="${pos(394, 188, 1108)};display:grid;grid-template-columns:minmax(0,820px) 264px;gap:24px"><div style="height:640px;overflow:hidden"><div style="transform:translateY(${-scroll}px);padding-bottom:12px">` +
      plan.meals.map((meal) => Box(Flex(Flex(I("grip-vertical", 16) + `<b style="font-size:17px">${meal.name}</b>`) + Flex(Small(meal.time) + I("chevron-down", 15)), `height:60px;padding:0 16px;justify-content:space-between;border-bottom:1px solid ${C.border}`) + `<div style="padding:0 20px 14px">${Flex(`<span>Alimento</span><span>Quantidade · kcal</span>`, `height:34px;font-size:11px;color:${C.muted};justify-content:space-between`)}${meal.items.map((it) => Flex(`<span style="max-width:440px">${food(it.food).name}${Small("TACO", "font-size:10px")}</span><span style="white-space:nowrap">${it.grams} g · ${fmt((food(it.food).per100g.kcal * it.grams) / 100)} kcal</span>`, `min-height:52px;border-top:1px solid ${C.border};font-size:12px;justify-content:space-between`)).join("")}${Small("Adicionar observações da refeição", "margin-top:12px")}</div>`, "padding:0;margin-bottom:24px")).join("") +
      `</div></div>` + Box(`<b style="font-size:15px">Resumo nutricional</b>` + Small("Total do plano · 4 refeições", "margin-top:20px") + `<div style="font-family:var(--serif);font-size:36px;margin-top:8px;color:${C.moss}">${fmt(plan.totals.kcal)} <span style="font-size:14px">kcal</span></div>` + Line() + [["Proteínas", plan.totals.protein], ["Carboidratos", plan.totals.carbs], ["Lipídeos", plan.totals.fat]].map(([l, v]) => Flex(`<span style="color:${C.muted}">${l}</span><b>${fmt(v, 1)} g</b>`, "justify-content:space-between;font-size:12px;margin-top:20px")).join("") + Line() + Small("Meta energética: " + fmt(plan.targetKcal) + " kcal"), "padding:18px;height:380px;background:#f8f9f5") + `</div>`;
  }
  // pote ilustrativo (produto fictício de demonstração), desenhado em código
  const JAR = (s = 100) => `<svg width="${s}" height="${s}" viewBox="0 0 100 100"><rect x="0" y="0" width="100" height="100" fill="#f6f7f3"/><ellipse cx="50" cy="88" rx="26" ry="4" fill="#00000012"/><rect x="28" y="18" width="44" height="12" rx="3" fill="#4f5947"/><rect x="25" y="28" width="50" height="60" rx="8" fill="#8a9a7e"/><rect x="25" y="44" width="50" height="26" fill="#eef1e8"/><text x="50" y="55" text-anchor="middle" font-family="Plus Jakarta Sans" font-size="7" font-weight="600" fill="#21251f">CREATINA</text><text x="50" y="64" text-anchor="middle" font-family="Plus Jakarta Sans" font-size="5" fill="#606a57">monohidratada</text></svg>`;
  /* s: { query, resultOpen, selected, edit, posology, focus, uploading, uploaded, notes, saved, toast } */
  function Supplements(s) {
    const sup = (window.DEMO_PLAN && window.DEMO_PLAN.supplement) || { posology: "3 g ao dia, diluídos em água.", notes: "Escolher produto sem amendoim ou traços." };
    let html = `<div style="${pos(504, 190, 896)}">` + Box(Flex(`<b style="font-family:var(--serif);font-weight:400;font-size:23px">Suplementos</b>` + Btn(I("plus", 14) + "Adicionar suplemento"), "justify-content:space-between") +
      `<div style="margin-top:22px;position:relative">${Input({ placeholder: "Buscar suplemento...", value: s.query || "", focus: !!s.query && !s.selected })}${s.resultOpen ? `<div style="position:absolute;top:44px;width:100%;z-index:12">${Box(Flex(`<b style="font-size:14px">Creatina monohidratada</b>` + I("plus", 17), "justify-content:space-between"), "padding:15px;box-shadow:0 10px 25px #00000015;background:" + (s.resultHl ? "#f2f4ed" : "#fff"))}</div>` : ""}</div>` +
      (s.selected ? Box(Flex(`<div><b style="font-size:16px">Creatina monohidratada</b>${Small(sup.posology.replace(/\.$/, ""), "margin-top:7px")}</div>` + IconBtn(I("pencil", 16)), "justify-content:space-between") + (s.saved ? `<div style="margin-top:18px;width:100px;height:100px;border:1px solid ${C.border};border-radius:9px;overflow:hidden">${JAR(100)}</div>` : ""), "padding:17px;margin-top:25px;background:#fafbf8") : ""), "padding:18px") + `</div>`;
    if (s.edit) html += Modal(Input({ label: "Posologia", placeholder: "Ex: 30g, 2 cápsulas por dia, durante 30 dias...", value: s.posology || "", focus: s.focus === "pos" }) + Input({ label: "Marcas Recomendadas", placeholder: "Adicionar outra marca...", st: "margin-top:18px" }) +
      Small("Fotos extras do Produto", `margin-top:18px;color:${C.ink};font-weight:500`) + Flex((s.uploaded ? `<div style="width:86px;height:86px;border-radius:7px;border:1px solid ${C.border};overflow:hidden;opacity:${s.uploaded}">${JAR(86)}</div>` : "") + `<div style="width:86px;height:86px;border:2px dashed ${C.border};border-radius:7px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;color:${C.muted}">${I("upload", 20)}${Small(s.uploading ? "Enviando..." : "Adicionar")}</div>`, "margin-top:10px;gap:8px") +
      Small("Máximo 8 fotos extras. Selecione várias de uma vez. JPG, PNG.", "font-size:11px;margin-top:8px") + Input({ label: "Observações", value: s.notes || "", focus: s.focus === "notes", st: "margin-top:19px" }) + Flex(Btn("Cancelar") + Btn("Salvar", true, hl(s.saveHl || 0, 10)), "margin-top:24px;justify-content:flex-end"),
      { title: "Editar Recomendação", subtitle: "Creatina monohidratada", width: 448, top: 130, op: s.editOp == null ? 1 : s.editOp });
    if (s.toast) html += Toast("Recomendação salva", "Foto adicionada à prescrição", s.toast);
    return html;
  }
  function PublishModal(s) {
    return Modal(`<div style="font-size:14px">Mariana Alves</div>${Line()}` + ["Plano alimentar", "Fórmulas", "Suplementos", "Orientações"].map((t, i) => { const on = i === 0 || (i === 2 && s.supl); return Flex(Flex(`<div style="width:16px;height:16px;border-radius:4px;border:1px solid ${on ? C.moss : C.border};background:${on ? C.moss : "#fff"};display:grid;place-items:center">${on ? I("check", 12, "#fff", 3) : ""}</div><span style="font-size:14px">${t}</span>`) + Small(i === 0 ? "4 refeições" : i === 2 ? "1 suplemento" : "Sem conteúdo"), `justify-content:space-between;height:52px;border-bottom:1px solid ${C.border}`); }).join("") +
      Flex(Btn("Cancelar") + Btn("Salvar e ativar prescrição", true, hl(s.goHl || 0, 10)), "justify-content:flex-end;margin-top:26px"),
      { title: "Ativar prescrição para o paciente", subtitle: "Escolha as seções da prescrição que ficarão disponíveis no portal.", width: 720, top: 203, op: s.op == null ? 1 : s.op });
  }

  /* ---------- 7. Portal do paciente (celular 410×790) ---------- */
  /* s: { tab:'Refeições'|'Suplementos', open:'breakfast'|'lunch'|null, scroll } */
  function Phone(s) {
    const plan = window.DEMO_PLAN; const food = (id) => plan.foods.find((f) => f.id === id);
    const sup = plan.supplement;
    const meals = plan.meals.map((meal) => `<div style="border:1px solid #e5e1da;border-radius:14px;background:#fff;margin-bottom:14px">${Flex(`<div><b style="font-size:14px">${meal.name}</b>${Small(meal.time)}</div>` + I("chevron-down", 15), "height:67px;padding:0 16px;justify-content:space-between")}` +
      (s.open === meal.id ? `<div style="border-top:1px solid #e5e1da;padding:0 16px 8px">${meal.items.map((it) => `<div style="padding:11px 0;border-bottom:1px solid #ece9e3;font-size:12px"><b style="font-weight:500">${food(it.food).name}</b>${Small(`${it.measure} · ${it.grams} g`, "font-size:11px;margin-top:4px")}</div>`).join("")}</div>` : "") + `</div>`).join("");
    const supl = `<div style="border:1px solid #e5e1da;border-radius:14px;background:#fff;padding:16px"><b style="font-size:14px">${sup.name}</b>${Small(sup.posology, "margin-top:10px")}${Small(sup.notes, "margin-top:8px")}<div style="margin-top:12px;display:flex;justify-content:center">${JAR(240)}</div></div>`;
    return `<div style="width:410px;height:790px;border:8px solid #242623;border-radius:43px;box-shadow:0 25px 70px #1c261d22;background:#faf9f7;overflow:hidden;position:relative;font-family:var(--sans);color:${C.ink}">` +
      Flex(`<b>9:41</b><div style="width:92px;height:18px;background:#242623;border-radius:20px"></div><span>100%</span>`, "height:30px;padding:0 25px;justify-content:space-between;font-size:10px") +
      `<div style="padding:22px 22px 0">${Small("Seu acompanhamento", "font-size:11px;color:#8b8882")}${Flex(`<div style="font-size:27px;font-weight:600">Plano</div>` + Av("Mariana Alves", 32), "justify-content:space-between;margin:8px 0 18px")}` +
      `<div style="display:flex;gap:20px;border-bottom:1px solid #e5e1da;padding-bottom:14px;white-space:nowrap;font-size:12px;color:#8b8882">${["Refeições", "Fórmulas", "Suplementos", "Orientações"].map((t) => `<span style="font-weight:${s.tab === t ? 600 : 400};color:${s.tab === t ? "#212121" : "#8b8882"}">${t}</span>`).join("")}</div>` +
      Small("Plano alimentar inicial", "font-size:11px;margin:22px 0 13px;color:#8b8882") +
      `<div style="height:500px;overflow:hidden"><div style="transform:translateY(${-(s.scroll || 0)}px)">${s.tab === "Suplementos" ? supl : meals}</div></div></div>` +
      `<div style="position:absolute;bottom:0;left:0;right:0;height:68px;background:#faf9f7;border-top:1px solid #e5e1da;display:flex;align-items:center;justify-content:space-around;font-size:10px;color:#8b8882">${["Início", "Plano", "Diário", "Perfil"].map((t) => `<div style="text-align:center;color:${t === "Plano" ? C.moss : "inherit"}"><div style="width:22px;height:3px;background:${t === "Plano" ? C.moss : "#dcd9d3"};margin:0 auto 10px;border-radius:3px"></div>${t}</div>`).join("")}</div></div>`;
  }

  /* ---------- 8. Meu Negócio ---------- */
  function BizSidebar(finance) {
    const groups = [["Perfil", ["Dados pessoais", "Marca", "Locais de atendimento"]], ["Atendimento", ["Formulários", "Jornada do paciente", "Modelos de transcrição", "Extensão"]], ["Clínica", ["Biomarcadores", "Alimentos e Receitas", "Grupos de Equivalência", "Meus Modelos"]], ["Financeiro", ["Dados Financeiros", "Planos de Pagamento", "Conta de recebimentos", "Cobranças"]]];
    return `<aside style="${pos(0, 100, 256, 760)};border-right:1px solid ${C.border};background:#fff;padding:18px">${Flex(I("building", 17, C.moss) + `<b style="font-size:13px">Clínica Camila Martins</b>`, "height:40px;margin-bottom:18px")}<div style="padding:11px 10px;border-radius:8px;background:${finance ? "#fff" : "#edf0e7"};font-size:13px">${Flex(I("chart-column", 15) + "Painel de controle")}</div>` +
      groups.map(([g, items]) => `<div style="margin-top:18px">${Small(g, "font-size:10px;margin-bottom:6px")}${items.map((t) => Flex(I(g === "Financeiro" ? "credit-card" : "file-text", 14) + `<span>${t}</span>`, `font-size:12.5px;padding:8px 10px;background:${finance && t === "Cobranças" ? "#edf0e7" : "transparent"};color:${t === "Cobranças" && finance ? C.ink : C.muted};border-radius:7px`)).join("")}</div>`).join("") + `</aside>`;
  }
  /* s: { finance, filterOpen, paid, scroll(0..1), bars(0..1) } */
  function Business(s) {
    let body;
    if (s.finance) {
      body = `<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:24px">${[["Previsto", "R$ 1.550,00", "6 cobranças"], ["Pago", "R$ 800,00", "3 cobranças"], ["Pendente", "R$ 750,00", "3 cobranças"], ["Em atraso", "R$ 0,00", "0 cobranças"]].map(([t, v, d]) => Box(Small(t, "font-size:14px") + `<b style="font-size:21px;display:block;margin:8px 0">${v}</b>` + Small(d, "font-size:11px"), "padding:20px")).join("")}</div>` +
        `<div style="border:1px solid ${C.border};border-radius:14px;background:#fff;position:relative">${Flex(`<div style="font-family:var(--serif);font-size:20px">Cobranças de consultas</div>` + Flex(Input({ placeholder: "Buscar paciente ou consulta", st: "width:260px" }) + Btn((s.paid ? "Pagas" : "Todos os status") + I("chevron-down", 13), false, `height:40px;width:180px;justify-content:space-between;${s.filterOpen ? `border-color:${C.moss}` : ""}`)), `justify-content:space-between;padding:20px;border-bottom:1px solid ${C.border}`)}` +
        (s.filterOpen ? `<div style="position:absolute;right:20px;top:72px;width:180px;z-index:30">${Box(["Todos os status", "A receber", "Pendentes", "Em atraso", "Pagas", "Canceladas"].map((t, i) => `<div style="height:30px;padding:7px 10px;font-size:12px;background:${i === 4 && s.filterHover ? "#edf0e7" : "transparent"};border-radius:6px">${t}</div>`).join(""), "padding:6px;box-shadow:0 10px 25px #00000020")}</div>` : "") +
        `<div style="display:grid;grid-template-columns:220px 260px 150px 150px 150px 130px 80px;padding:15px 20px;font-size:12px;color:${C.muted};border-bottom:1px solid ${C.border}">${["Paciente", "Consulta e parcela", "Previsto", "Pago", "Pendente", "Status", "Detalhes"].map((t) => `<span>${t}</span>`).join("")}</div>` +
        [["Mariana Alves", "06/10/2026 · Parcela 1/1", "250,00"], ["Ana Costa", "06/10/2026 · Parcela 1/1", "250,00"], ["Pedro Lima", "05/10/2026 · Parcela 1/1", "300,00"]].map(([n, d, v], i) => `<div style="display:grid;grid-template-columns:220px 260px 150px 150px 150px 130px 80px;align-items:center;padding:23px 20px;font-size:13px;border-bottom:1px solid ${C.border};${i === 0 && s.rowHl ? `background:rgba(237,240,231,${s.rowHl})` : ""}">${Flex(Av(n, 28) + `<b style="font-weight:500">${n}</b>`)}${Small(d)}<span>R$ ${v}</span><span>R$ ${v}</span><span>R$ 0,00</span>${Pill(I("check", 12) + "Paga")}<span style="color:${C.muted}">Ver</span></div>`).join("") + `</div>`;
    } else {
      const b = s.bars == null ? 1 : s.bars;
      body = Flex(`<div><div style="font-family:var(--serif);font-size:22px">Visão operacional</div>${Small("Pacientes da clínica e consultas no período selecionado.", "font-size:13px;margin-top:6px")}</div>` + Btn("Filtrar"), "justify-content:space-between") +
        `<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:18px 0 24px">${[["Pacientes", "42", "Pacientes cadastrados"], ["Consultas", "18", "No período selecionado"]].map(([t, v, d]) => Box(Flex(Flex(`<div style="padding:11px;background:${C.soft};border-radius:9px">${I("users", 17, C.moss)}</div><div><b style="font-size:14px">${t}</b>${Small(d)}</div>`) + `<b style="font-size:30px;font-weight:600">${v}</b>`, "justify-content:space-between"), "padding:18px")).join("")}</div>` +
        `<div style="border:1px solid ${C.border};border-radius:14px;background:#fff"><div style="padding:19px;border-bottom:1px solid ${C.border}"><div style="font-family:var(--serif);font-size:22px">Resumo financeiro</div>${Small("Receitas e despesas pela data do lançamento; valores a receber pela data da consulta.", "margin-top:6px")}</div><div style="display:grid;grid-template-columns:repeat(4,1fr)">${[["A receber", "R$ 1.250,00", "Inclui parcelas em atraso"], ["Receitas", "R$ 8.250,00", "Recebimentos no período"], ["Despesas", "R$ 1.800,00", "Pagamentos no período"], ["Saldo", "R$ 6.450,00", "Receitas menos despesas"]].map(([t, v, d], i) => `<div style="padding:21px;border-right:${i < 3 ? `1px solid ${C.border}` : "0"}">${Flex(Small(t, "font-size:12px") + (i < 2 ? I("arrow-up-right", 14, C.muted) : ""), "justify-content:space-between")}<div style="font-size:24px;font-weight:600;color:${C.moss};margin-top:12px">${v}</div>${Small(d, "font-size:10px;margin-top:7px")}</div>`).join("")}</div></div>` +
        `<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:24px">${[false, true].map((bal) => Box(`<div style="font-family:var(--serif);font-size:21px">${bal ? "Evolução do saldo" : "Receitas e despesas"}</div>` + Small(bal ? "Receitas menos despesas, acumuladas desde o início do período." : "Movimentações realizadas no período selecionado.", "margin-top:5px;font-size:11px") +
          `<svg width="100%" height="205" viewBox="0 0 570 205" style="margin-top:12px">${[0, 1, 2, 3].map((i) => `<line x1="50" x2="560" y1="${35 + i * 43}" y2="${35 + i * 43}" stroke="${C.border}" stroke-dasharray="3 3"/><text x="0" y="${39 + i * 43}" fill="${C.muted}" font-size="10">${(bal ? [9, 6, 3, 0] : [3, 2, 1, 0])[i]} mil</text>`).join("")}` +
          (bal ? `<path d="M60 156.475H144V146.442H228V134.975H312V119.208H396V99.858H480V71.55H550" fill="none" stroke="${C.moss}" stroke-width="2.5" pathLength="1" stroke-dasharray="1" stroke-dashoffset="${1 - b}"/>` : [625, 850, 1050, 1400, 1800, 2525].map((v, i) => { const pp = Math.max(0, Math.min(1, b * 6 - i * 0.8)); const h = (v / 3000) * 129 * pp, e = ([100, 150, 250, 300, 450, 550][i] / 3000) * 129 * pp; return `<rect x="${74 + i * 80}" y="${164 - h}" width="25" height="${h}" rx="3" fill="${C.moss}"/><rect x="${102 + i * 80}" y="${164 - e}" width="18" height="${e}" rx="3" fill="#969c90"/>`; }).join("")) +
          ["Mai", "Jun", "Jul", "Ago", "Set", "Out"].map((t, i) => `<text x="${77 + i * 80}" y="185" fill="${C.muted}" font-size="11">${t}</text>`).join("") + `</svg>` + Flex(`<span>${bal ? "Saldo no período" : "Receitas"}</span>` + (bal ? "" : "<span>Despesas</span>"), `font-size:10px;color:${C.muted};gap:20px`), "padding:19px;height:305px")).join("")}</div>`;
    }
    return BizSidebar(s.finance) + `<div style="${pos(292, 135 - (s.finance ? 0 : (s.scroll || 0) * 230), 1268)}">${Flex(`<div><div style="font-family:var(--serif);font-size:32px">${s.finance ? "Cobranças" : "Meu Negócio"}</div>${Small(s.finance ? "Valores previstos, pagos e pendentes das consultas em uma única visão." : "Visão geral da sua clínica", "font-size:14px;margin-top:6px")}</div>` + (s.finance ? Btn(I("refresh-cw", 13) + "Atualizar") : Btn("Últimos 12 meses " + I("chevron-down", 13))), "justify-content:space-between;margin-bottom:28px")}${body}</div>`;
  }

  window.UI = { C, W, H, I, Av, Btn, Pill, Box, Small, Flex, BrowserBar, AppHeader, Modal, Toast, WhatsApp, ScheduleModal, TasksDrawer, Home, ClinicalSidebar, PatientTop, Overview, Exams, RecordingPanel, SEGS, PrescriptionHub, EnergyModal, EditorHeader, SideStub, MealEditor, CompletePlan, Supplements, PublishModal, Phone, Business, MSG, P, EXAM, JAR, WA_LOGO, bubbleH, area, stamp };
})();
