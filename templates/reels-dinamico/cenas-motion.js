/* Cenas de motion em código (31/10/2026, segunda leva dos Reels "dor + plataforma").
   Regra do Diego: o motion conta a história; imagem pronta é só apoio. Todas as cenas respeitam a área segura
   (texto entre y 240 e y 1400, nada de texto na coluna de botões à direita abaixo de y 940). Ver docs/area-segura.md
   e docs/motion-cenas.md (seção "Motion 2").
   Tudo é função pura de t. Cada cena recebe (s, e) e devolve update(t). */
window.CENAS_MOTION = (H) => {
  const { el, set, prog, ease, lerp, clamp, spring, $, $$ } = H, base = H.base || "../../";
  const NS = "http://www.w3.org/2000/svg";
  const sv = (tag, a = {}) => { const n = document.createElementNS(NS, tag); for (const k in a) n.setAttribute(k, a[k]); return n; };
  const pop = (n, t, a, extra = "", from = .6) => { const p = spring(t, a, "pop"); set(n, { opacity: clamp(p * 2), transform: `${extra} scale(${lerp(from, 1, p)})` }); return p; };
  const typed = (txt, t, a, cps = 22) => { if (t < a) return ""; const n = Math.min(txt.length, Math.floor((t - a) * cps)); return txt.slice(0, n); };
  const blink = (t) => (Math.floor(t * 2.4) % 2 === 0 ? 1 : 0);
  const txt = (node, v) => { if (node.textContent !== v) node.textContent = v; };
  const card = (host, cls, html, x, y, w) => { const c = el("div", "mc " + cls, html); set(c, { left: x + "px", top: y + "px", width: w + "px", opacity: 0 }); host.appendChild(c); return c; };
  // tecla física (Ctrl, C, V...) com sombra que encolhe no toque
  const keycap = (host, label, x, y, w = 150) => { const k = el("div", "kcap", `<b>${label}</b>`); set(k, { left: x + "px", top: y + "px", width: w + "px", opacity: 0 }); host.appendChild(k); return k; };
  const press = (k, t, at) => { const a = pop(k, t, at - .25, "", .4); const d = prog(t, at, at + .06) * (1 - prog(t, at + .14, at + .3)); set(k, { transform: `translateY(${d * 14}px) scale(${lerp(.4, 1, a)})`, boxShadow: `0 ${lerp(16, 3, d)}px 0 var(--kcap-edge), 0 ${lerp(30, 8, d)}px 40px rgba(0,0,0,.45)` }); return a; };

  return {
    // ===== form: cadastro preenchido campo a campo (dados copiados do WhatsApp), com Ctrl+C / Ctrl+V entre campos
    // s.titulo, s.y, s.campos [{l, v, at, cps}], s.teclas [{at, k: ["Ctrl","V"]}], s.erro {campo, at}, s.contador {at, t}
    form(s, e) {
      const y0 = s.y ?? 300, F = s.campos || [];
      const C = card(e, "form", `<div class="mh"><i></i>${s.titulo || "Novo paciente"}</div>` + F.map((f) => `<div class="fl"><small>${f.l}</small><div class="in"><span></span><u></u></div></div>`).join(""), 110, y0, 860);
      const rows = $$(".fl", C).map((r, i) => ({ ...F[i], el: r, sp: $("span", r), cur: $("u", r) }));
      const K = (s.teclas || []).map((q) => ({ ...q, keys: q.k.map((lb, j) => keycap(e, lb, 560 + j * 180 - (q.k.length - 2) * 90, (s.ky ?? 1180), lb.length > 2 ? 170 : 150)) }));
      const ct = s.contador ? el("div", "mcount", "") : null; if (ct) { e.appendChild(ct); set(ct, { top: (y0 - 90) + "px" }); }
      return (t) => {
        pop(C, t, s.at, `translateY(${(1 - clamp(prog(t, s.at, s.at + .5, ease.out))) * 80}px)`, .9);
        let active = -1;
        rows.forEach((r, i) => { const v = typed(r.v, t, r.at, r.cps ?? 26); txt(r.sp, v); if (t >= r.at) active = i;
          const done = v.length === r.v.length && t > r.at; r.el.classList.toggle("on", t >= r.at && !done || (i === active && t < r.at + 1.2));
          const ER = s.erros || (s.erro ? [s.erro] : []), eo = ER.filter((x) => x.campo === i && t >= x.at && (x.ate == null || t < x.ate)).pop(), er = !!eo; r.el.classList.toggle("err", er);
          if (er) { const k = t - eo.at; set(r.el, { transform: `translateX(${Math.sin(k * 60) * 14 * Math.exp(-k * 6)}px)` }); } });
        rows.forEach((r, i) => set(r.cur, { opacity: i === active ? blink(t) : 0 }));
        K.forEach((q) => { const out = q.out ?? q.at + .9; q.keys.forEach((k, j) => { press(k, t, q.at + j * .12); if (t > out) set(k, { opacity: 1 - prog(t, out, out + .2) }); }); });
        if (ct) { const p = prog(t, s.contador.at, s.contador.at + .3, ease.out); txt(ct, s.contador.t); set(ct, { opacity: p, transform: `translateY(${(1 - p) * 30}px)` }); }
      };
    },

    // ===== escopo das duas dores (02/11/2026, docs/escopo-dores.md) =====
    // fala: a paciente conta a rotina na consulta. Avatar com a inicial (sem foto), anéis e onda de voz; o que ela diz
    // sai dela em balões, um por linha, alternando esquerda e direita (tudo entre y 240 e 1400, fora da coluna de botões).
    // s.nome, s.sub, s.ini, s.y (topo do avatar), s.falas [{t, at}], s.tcala (a onda baixa), s.marca {i, at} (grifa um balão)
    fala(s, e) {
      const y0 = s.y ?? 400, F = s.falas || [];
      const W = el("div", "fala", `<div class="rg"></div><div class="rg"></div><div class="av">${s.ini || (s.nome || "P")[0]}</div><div class="nm">${s.nome || "Paciente"}${s.sub ? `<small>${s.sub}</small>` : ""}</div><div class="wv">${"<i></i>".repeat(30)}</div>`); e.appendChild(W);
      const av = $(".av", W), nm = $(".nm", W), RG = $$(".rg", W), BR = $$(".wv i", W), wv = $(".wv", W);
      set(av, { top: y0 + "px" }); RG.forEach((r) => set(r, { top: y0 + "px" })); set(nm, { top: (y0 + 240) + "px" }); set(wv, { top: (y0 + 335) + "px" });
      const yc = y0 + 490, gap = Math.min(104, (1316 - yc) / Math.max(1, F.length - 1)); // balão tem ~84 px de altura
      const C = F.map((f, k) => { const d = el("div", "ch", f.t); W.appendChild(d); set(d, k % 2 ? { right: "150px", top: (yc + k * gap) + "px" } : { left: "90px", top: (yc + k * gap) + "px" }); return { ...f, el: d }; });
      let O = null; const tc = s.tcala ?? 1e9, mk = s.marca;
      return (t) => {
        if (!O) O = C.map((c) => [540 - (c.el.offsetLeft + c.el.offsetWidth / 2), y0 + 110 - (c.el.offsetTop + c.el.offsetHeight / 2)]);
        const pa = spring(t, s.at - .2, "pop");
        set(av, { opacity: clamp(pa * 2), transform: `scale(${lerp(.5, 1, clamp(pa, 0, 1.1))})` });
        set(nm, { opacity: prog(t, s.at, s.at + .3) });
        RG.forEach((r, k) => { const a = t - s.at - k * .45, q = a > 0 ? (a % .9) / .9 : 0; set(r, { opacity: a > 0 && t < tc ? (1 - q) * .7 : 0, transform: `scale(${1 + q * .55})` }); });
        const amp = clamp((t - s.at + .1) * 4) * lerp(1, .12, prog(t, tc - .1, tc + .3, ease.inOut));
        BR.forEach((b, j) => set(b, { height: (12 + 120 * amp * (.3 + .7 * Math.abs(Math.sin(t * 9.1 + j * 1.27) * Math.sin(t * 3.9 + j * .71)))) + "px" }));
        C.forEach((c, k) => { const p = spring(t, c.at, "pop"), f = prog(t, c.at, c.at + .35, ease.out), [dx, dy] = O[k];
          set(c.el, { opacity: clamp(p * 2), transform: `translate(${dx * (1 - f)}px, ${dy * (1 - f)}px) scale(${lerp(.25, 1, clamp(p, 0, 1.1))})` }); });
        if (mk) { const m = $(".mark", C[mk.i].el); if (m) set(m, { backgroundSize: `${prog(t, mk.at, mk.at + .4, ease.out) * 100}% 100%` }); }
      };
    },
    // direct: fecho do escopo de 02/11. Conversa de direct genérica (sem logo de app de terceiros) com o perfil da Cauly;
    // o dedo toca o campo, a mensagem é digitada e enviada. s.titulo, s.t2 + s.at2 (troca do título), s.perfil, s.sub,
    // s.msg, s.ttoque, s.tdig [início, fim], s.tenvia
    direct(s, e) {
      const msg = s.msg || "Quero testar";
      const D = el("div", "direct", `<div class="tt t1">${s.titulo || ""}</div><div class="tt t2">${s.t2 || ""}</div><div class="sh"><div class="hd"><div class="av"><img src="${base}brand/logo/cauly-logo-mark-light.png"></div><div><b>${s.perfil || "caulyapp"}</b><small>${s.sub || "Cauly"}</small></div></div><div class="bd"><div class="bl">${msg}</div><div class="st">Enviada</div></div><div class="in"><div class="fd"><span class="ph">Mensagem...</span><span class="tx"></span><i class="cur"></i></div><div class="sd">Enviar</div></div></div><div class="nts">${(s.nutris || []).map((n) => `<div class="nt"><i>${n}</i><b>✓</b></div>`).join("")}</div><div class="dedo"></div>`); e.appendChild(D);
      const NT = $$(".nt", D), sel = s.sel || [], tsel = s.tsel ?? s.at + 1.6;
      const sh = $(".sh", D), t1 = $(".t1", D), t2 = $(".t2", D), fd = $(".fd", D), ph = $(".ph", D), tx = $(".tx", D), cur = $(".cur", D), sd = $(".sd", D), bl = $(".bl", D), st = $(".st", D), dd = $(".dedo", D);
      const ta = s.ttoque ?? s.at + 1, d0 = s.tdig ? s.tdig[0] : ta + .4, d1 = s.tdig ? s.tdig[1] : d0 + .7, te = s.tenvia ?? d1 + .4, a2 = s.at2 ?? 1e9;
      let P = null;
      return (t) => {
        if (!P) { const o = (n) => { let x = 0, y = 0; for (let k = n; k && k !== D; k = k.offsetParent) { x += k.offsetLeft; y += k.offsetTop; } return [x + n.offsetWidth / 2 - 45, y + n.offsetHeight / 2 - 45]; }; P = { f: o(fd), b: o(sd) }; }
        const tsh = NT.length ? a2 - .15 : s.at + .1, ps = spring(t, tsh, "settle"); set(sh, { opacity: t >= tsh - .02 ? 1 : 0, transform: `translateY(${(1 - ps) * 1000}px)` });
        const fo = prog(t, a2 - .3, a2 + .1);
        NT.forEach((n, k) => { const p = spring(t, s.at + .35 + k * .18, "pop"), on = sel.includes(k), c = spring(t, tsel + sel.indexOf(k) * .25, "pop");
          set(n, { opacity: clamp(p * 2) * (1 - fo) * (t >= tsel && !on ? .3 : 1), transform: `scale(${lerp(.4, 1, clamp(p, 0, 1.1)) * (on ? 1 + .08 * clamp(c) : 1)})` });
          set($("b", n), { opacity: on && t >= tsel + sel.indexOf(k) * .25 ? clamp(c * 2) : 0, transform: `scale(${lerp(.3, 1, clamp(c, 0, 1.1))})` }); });
        const p1 = spring(t, s.at + .15, "settle"), sw = prog(t, a2 - .15, a2 + .15), p2 = spring(t, a2, "settle");
        set(t1, { opacity: clamp(p1 * 2) * (1 - sw), transform: `translateY(${(1 - clamp(p1)) * 40 - sw * 30}px)` });
        set(t2, { opacity: t >= a2 ? clamp(p2 * 2) : 0, transform: `translateY(${(1 - clamp(p2)) * 40}px)` });
        const n = t >= te ? 0 : Math.round(prog(t, d0, d1) * msg.length), tv = msg.slice(0, n); if (tx.textContent !== tv) tx.textContent = tv;
        set(ph, { display: t >= ta && t < te || n ? "none" : "inline" }); set(cur, { opacity: t >= ta && t < te && Math.floor(t * 3) % 2 === 0 ? 1 : 0 });
        const press = (a) => prog(t, a, a + .08) * (1 - prog(t, a + .12, a + .3));
        set(sd, { opacity: n === msg.length || t >= te ? 1 : .35, transform: `scale(${1 - .1 * press(te)})` });
        const pb = spring(t, te + .05, "pop"); set(bl, { opacity: t >= te ? clamp(pb * 2) : 0, transform: `translateY(${(1 - clamp(pb)) * 40}px) scale(${lerp(.7, 1, clamp(pb, 0, 1.1))})`, transformOrigin: "100% 100%" });
        set(st, { opacity: prog(t, te + .5, te + .8) });
        const m1 = prog(t, ta - .6, ta - .05, ease.inOut), m2 = prog(t, te - .5, te - .05, ease.inOut);
        set(dd, { left: lerp(lerp(880, P.f[0], m1), P.b[0], m2) + "px", top: lerp(lerp(1800, P.f[1], m1), P.b[1], m2) + "px", opacity: prog(t, ta - .7, ta - .5) * (1 - prog(t, te + .4, te + .7)), transform: `scale(${1 - .2 * (press(ta) + press(te))})` });
      };
    },
    // ===== teclas: combinação de teclas gigante repetida (Ctrl+C, Ctrl+V...) com contador de vezes
    // s.seq [{at, k: ["Ctrl","C"]}], s.y, s.vezes {at0, t: "x14"}
    teclas(s, e) {
      const y = s.y ?? 760, Q = (s.seq || []).map((q) => ({ ...q, keys: q.k.map((lb, j) => keycap(e, lb, 540 - (q.k.length * 230) / 2 + j * 250, y, lb.length > 2 ? 230 : 200)) }));
      Q.forEach((q) => q.keys.forEach((k) => k.classList.add("big")));
      const ct = el("div", "mcount big", ""); e.appendChild(ct); set(ct, { top: (y + 300) + "px" });
      return (t) => {
        Q.forEach((q, i) => { const nx = Q[i + 1]; const out = nx ? nx.at - .08 : 1e9; q.keys.forEach((k, j) => { press(k, t, q.at + j * .1); set(k, { opacity: t < q.at - .25 || t > out ? 0 : 1 }); }); });
        const n = Q.filter((q) => t >= q.at).length; txt(ct, s.rotulo ? `${s.rotulo} ${n}` : (s.vezes && t >= s.vezes.at ? s.vezes.t : n ? "x" + n : ""));
        const last = Math.max(...Q.map((q) => q.at).filter((a) => a <= t), -9), b = prog(t, last, last + .05) * (1 - prog(t, last + .1, last + .35));
        set(ct, { opacity: n ? 1 : 0, transform: `scale(${1 + b * .25})` });
      };
    },

    // ===== planilha: grade, barra de fórmula digitada, células preenchidas e uma célula que quebra (#REF!)
    // s.formula {at, t}, s.rotulos [linha A], s.celulas [{at, c: "B3", v}], s.quebra {at, c}, s.y
    planilha(s, e) {
      const y0 = s.y ?? 330, R = s.linhas ?? 7, cols = ["", "A", "B", "C"];
      const grid = Array.from({ length: R + 1 }, (_, r) => `<div class="pr">${cols.map((c, j) => `<div class="pc ${r === 0 || j === 0 ? "hd" : ""}" data-c="${c}${r}">${r === 0 ? c : j === 0 ? r : j === 1 && s.rotulos && s.rotulos[r - 1] ? s.rotulos[r - 1] : ""}</div>`).join("")}</div>`).join("");
      const C = card(e, "plan", `<div class="fx"><b>fx</b><span></span><u></u></div><div class="pg">${grid}</div>`, 90, y0, 900);
      const fx = $(".fx span", C), fu = $(".fx u", C);
      const cells = (s.celulas || []).map((c) => ({ ...c, el: $(`[data-c="${c.c}"]`, C) }));
      const qb = s.quebra ? $(`[data-c="${s.quebra.c}"]`, C) : null;
      return (t) => {
        pop(C, t, s.at, "", .92);
        if (s.formula) { txt(fx, typed(s.formula.t, t, s.formula.at, s.formula.cps ?? 30)); set(fu, { opacity: t >= s.formula.at ? blink(t) : 0 }); }
        let cur = null;
        cells.forEach((c) => { const v = typed(c.v, t, c.at, 14); txt(c.el, v); if (t >= c.at) cur = c; c.el.classList.toggle("fill", t >= c.at); });
        $$(".pc.sel", C).forEach((x) => x.classList.remove("sel")); if (cur) cur.el.classList.add("sel");
        if (qb) { const on = t >= s.quebra.at; txt(qb, on ? "#REF!" : qb.dataset.v ?? qb.textContent); qb.classList.toggle("bad", on);
          const k = t - s.quebra.at; set(C, { transform: on && k < .6 ? `translateX(${Math.sin(k * 55) * 16 * Math.exp(-k * 5)}px)` : "none" }); if (on) cells.forEach((c) => c.el.classList.add("dim")); }
      };
    },

    // ===== confirma: lista de pacientes com "Confirma amanhã?" saindo uma a uma; tiques cinza viram azuis quando respondem
    // s.linhas [{nome, at, ok, resp}], s.foco {at, i}, s.y, s.titulo
    confirma(s, e) {
      const y0 = s.y ?? 300, L = s.linhas || [];
      const C = card(e, "conf", `<div class="mh"><i></i>${s.titulo || "Confirmações · amanhã"}</div>` + L.map((l) => `<div class="cr"><span class="av">${l.nome.split(" ").map((p) => p[0]).slice(0, 2).join("")}</span><div class="cn"><b>${l.nome}</b><p><span class="q">Confirma amanhã?</span><em class="tk">${TK}</em></p></div><span class="rs">${l.resp || "Confirmado"}</span></div>`).join(""), 90, y0, 900);
      const rows = $$(".cr", C).map((r, i) => ({ ...L[i], el: r, tk: $(".tk", r), rs: $(".rs", r) }));
      return (t) => {
        pop(C, t, s.at, "", .92);
        rows.forEach((r, i) => { const a = r.at ?? s.at + .3 + i * .35, p = prog(t, a, a + .3, ease.out);
          set(r.el, { opacity: p, transform: `translateX(${(1 - p) * 60}px)` });
          const lido = r.ok != null && t >= r.ok; r.tk.classList.toggle("lido", lido); set(r.rs, { opacity: lido ? prog(t, r.ok, r.ok + .2) : 0 });
          const f = s.foco && s.foco.i === i && t >= s.foco.at; r.el.classList.toggle("foco", f);
          if (f) { const k = t - s.foco.at; set(r.el, { transform: `scale(${1 + .06 * Math.min(1, k * 5)})` }); } });
      };
    },

    // ===== cadeira: consultório vazio desenhado; a luz acende sobre a cadeira da paciente que não veio
    // s.tluz, s.itens (mesa pronta: plano impresso, notebook)
    cadeira(s, e) {
      const S = sv("svg", { class: "mcad", viewBox: "0 0 1080 1920" }); e.appendChild(S);
      const g = sv("g"); S.appendChild(g);
      const luz = sv("path", { d: "M 470 300 L 610 300 L 900 1330 L 180 1330 Z", fill: "url(#mluz)" });
      const defs = sv("defs"); defs.innerHTML = `<linearGradient id="mluz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--obj-luz)" stop-opacity=".55"/><stop offset="1" stop-color="var(--obj-luz)" stop-opacity="0"/></linearGradient><radialGradient id="mchao"><stop offset="0" stop-color="var(--obj-luz)" stop-opacity=".35"/><stop offset="1" stop-color="var(--obj-luz)" stop-opacity="0"/></radialGradient>`;
      S.appendChild(defs); g.appendChild(luz);
      g.appendChild(sv("ellipse", { cx: 540, cy: 1330, rx: 380, ry: 60, fill: "url(#mchao)" }));
      g.appendChild(sv("rect", { x: 515, y: 0, width: 50, height: 300, fill: "var(--obj-ferro)" })); // fio da luminária
      const lamp = sv("path", { d: "M 440 300 Q 540 220 640 300 Z", fill: "var(--obj-ferro-2)" }); g.appendChild(lamp);
      const bulb = sv("ellipse", { cx: 540, cy: 302, rx: 60, ry: 14, fill: "var(--obj-luz)" }); g.appendChild(bulb);
      // cadeira (linhas grossas, estilo desenho técnico limpo)
      const ch = sv("g", { stroke: "var(--paper)", "stroke-width": 14, "stroke-linecap": "round", "stroke-linejoin": "round", fill: "none" });
      ch.innerHTML = `<path d="M 420 760 L 430 1080 L 660 1080 L 670 760"/><path d="M 400 1080 L 690 1080"/><path d="M 420 1080 L 400 1320 M 670 1080 L 690 1320 M 470 1080 L 460 1290 M 620 1080 L 630 1290"/><path d="M 430 860 L 660 860"/>`;
      g.appendChild(ch);
      // mesa da nutri à esquerda com o plano impresso
      const mesa = sv("g"); mesa.innerHTML = `<rect x="-40" y="1000" width="330" height="18" rx="6" fill="var(--obj-madeira)"/><rect x="0" y="1018" width="16" height="300" fill="var(--obj-madeira)"/><rect x="250" y="1018" width="16" height="300" fill="var(--obj-madeira)"/>
        <g transform="rotate(-8 140 985)"><rect x="70" y="960" width="150" height="40" rx="4" fill="var(--paper)"/><rect x="84" y="972" width="100" height="6" rx="3" fill="var(--obj-linha)"/><rect x="84" y="984" width="70" height="6" rx="3" fill="var(--obj-linha)"/></g>`;
      g.appendChild(mesa);
      return (t) => {
        const L = s.tluz ?? s.at + .3, on = prog(t, L, L + .08) * (0.85 + .15 * (t < L + .5 ? Math.abs(Math.sin((t - L) * 40)) : 1));
        set(luz, { opacity: on }); set(bulb, { opacity: .3 + on * .7 });
        const push = lerp(1, 1.08, prog(t, s.at, s.end, ease.inOut)); set(S, { transform: `scale(${push})`, transformOrigin: "540px 1000px" });
        set(ch, { opacity: prog(t, s.at, s.at + .3) });
      };
    },

    // ===== apps: telas de apps passando em sequência (agenda, WhatsApp, caderno, planilha, PDF), viram um leque
    // s.cards [{tipo, rotulo, at}], s.leque (t em que se abrem lado a lado), s.aviso {at, t}
    apps(s, e) {
      const W = s.w ?? 560, Hh = Math.round(W * 1.5), y0 = s.y ?? 360;
      const D = (s.cards || []).map((c, i) => { const d = card(e, "app " + c.tipo, `<div class="ah">${c.rotulo}</div><div class="ab">${APP[c.tipo] ? APP[c.tipo](c.linhas) : ""}</div>`, (1080 - W) / 2, y0, W); set(d, { height: Hh + "px" }); return { ...c, el: d, i }; });
      const av = s.aviso ? el("div", "maviso", `<i></i><div><small>Recepção</small><b>${s.aviso.t}</b></div>`) : null; if (av) e.appendChild(av);
      return (t) => {
        const n = D.length, lq = s.leque != null ? prog(t, s.leque, s.leque + .6, ease.inOut) : 0;
        D.forEach((d, i) => { const a = d.at ?? s.at + i * .5, p = spring(t, a, "settle"), shown = t >= a - .02;
          const later = D.filter((x, j) => j > i && t >= (x.at ?? s.at + j * .5)).length; // quantos já passaram por cima
          const stack = later * 1; const fsc = n > 3 ? .4 : .52, gap = n > 1 ? Math.min(250, (880 - W * fsc) / (n - 1)) : 0, fx = (i - (n - 1) / 2) * gap; // leque cabe entre x 100 e 980 (área segura)
          const x = lerp(lerp(900, 0, clamp(p)) - stack * 30, fx, lq), y = lerp(-stack * 26, 120 + Math.abs(i - (n - 1) / 2) * 30, lq), sc = lerp(1 - stack * .05, fsc, lq), r = lerp(lerp(8, 0, clamp(p)) - stack * 2, (i - (n - 1) / 2) * 7, lq);
          set(d.el, { opacity: shown ? 1 : 0, zIndex: i + 1, transform: `translate(${x}px, ${y}px) rotate(${r}deg) scale(${sc})`, filter: `brightness(${1 - Math.min(.45, stack * .18) * (1 - lq)})` }); });
        if (av) { const p = spring(t, s.aviso.at, "pop"); set(av, { opacity: clamp(p * 2), transform: `translateY(${(1 - clamp(p)) * -120}px)` }); }
      };
    },

    // ===== pdfcel: celular com o PDF do plano minúsculo; pinça para dar zoom, print (flash) e o print se perde na galeria
    // s.zoom [t0, t1], s.print t, s.galeria t
    pdfcel(s, e) {
      const P = el("div", "mphone", `<div class="scr"><div class="pg">${PDFPAGE}</div><div class="gal">${Array.from({ length: 24 }, (_, i) => `<i style="background:${GAL[i % GAL.length]}"></i>`).join("")}</div><div class="fl"></div></div><b class="f1"></b><b class="f2"></b>`); e.appendChild(P);
      const pg = $(".pg", P), gal = $(".gal", P), fl = $(".fl", P), f1 = $(".f1", P), f2 = $(".f2", P), shot = el("div", "mshot", PDFPAGE); e.appendChild(shot);
      return (t) => {
        const pe = s.cont ? 1 : spring(t, s.at, "settle"), es = s.esc ?? 1; set(P, { opacity: clamp(pe * 2), transform: `translateY(${(1 - pe) * 200 + (s.dy ?? 0)}px) scale(${es})`, transformOrigin: "50% 0" });
        const z = s.zoom ? prog(t, s.zoom[0], s.zoom[1], ease.inOut) : 0; set(pg, { transform: `scale(${lerp(1, 3.1, z)})` });
        const fv = s.zoom && t >= s.zoom[0] - .2 && t <= s.zoom[1] + .25; const d = lerp(30, 190, z);
        set(f1, { opacity: fv ? 1 : 0, transform: `translate(${-d}px, ${d * .6}px)` }); set(f2, { opacity: fv ? 1 : 0, transform: `translate(${d}px, ${-d * .6}px)` });
        if (s.print != null) { const k = t - s.print; set(fl, { opacity: k >= 0 && k < .25 ? 1 - k / .25 : 0 });
          const sp = prog(t, s.print + .15, s.print + .65, ease.inOut), gone = s.galeria != null ? prog(t, s.galeria, s.galeria + .5, ease.inOut) : 0;
          set(shot, { opacity: k >= .1 ? 1 - gone : 0, transform: `translate(${lerp(0, -250, sp) + gone * 120}px, ${lerp(0, 330, sp) + gone * 260}px) scale(${lerp(1, .32, sp) * (1 - gone * .6)}) rotate(${lerp(0, -6, sp)}deg)` }); }
        if (s.galeria != null) { const g = prog(t, s.galeria - .2, s.galeria + .3, ease.out), sc = prog(t, s.galeria + .3, s.end, ease.inOut);
          set(gal, { opacity: g, transform: `translateY(${-sc * 520}px)` }); }
      };
    },

    // ===== pdfvoa: o PDF chega no chat, é baixado, renomeado e cai numa pasta entre muitas
    // s.arquivo, s.nome (novo nome digitado), s.tbaixa, s.trenomeia, s.tpasta
    pdfvoa(s, e) {
      const B = card(e, "pdfb", `<i class="ic">PDF</i><div><b>${s.arquivo || "exames.pdf"}</b><small>3 páginas · PDF</small></div><span class="dl"><svg viewBox="0 0 40 40"><circle cx="20" cy="20" r="17" class="rg"/><path d="M20 11v15M13 20l7 7 7-7"/></svg></span>`, 150, s.y ?? 330, 780);
      const ring = $(".rg", B), F = card(e, "pdff", `<i class="ic big">PDF</i><div class="nm"><span></span><u></u></div>`, 290, 650, 500);
      const nm = $(".nm span", F), cu = $(".nm u", F);
      const P = card(e, "pasta", `<div class="tab"></div><div class="bd"><b>${s.pasta || "Pacientes 2026"}</b></div>`, 300, 1020, 480);
      return (t) => {
        pop(B, t, s.at, "", .85);
        const db = s.tbaixa ?? s.at + .6, dp = prog(t, db, db + .7); ring.style.strokeDashoffset = (107 * (1 - dp)).toFixed(1);
        const rn = s.trenomeia ?? db + .9, fp = spring(t, rn - .3, "pop"); set(F, { opacity: clamp(fp * 2) * (1 - prog(t, (s.tpasta ?? rn + 1.6) + .35, (s.tpasta ?? rn + 1.6) + .5)) });
        txt(nm, typed(s.nome || "exames_maria.pdf", t, rn, 18)); set(cu, { opacity: t >= rn && t < (s.tpasta ?? rn + 1.6) ? blink(t) : 0 });
        const tp = s.tpasta ?? rn + 1.6, pp = pop(P, t, tp - .35, "", .8), fall = prog(t, tp, tp + .4, ease.in);
        if (t >= tp) set(F, { transform: `translate(${lerp(0, 10, fall)}px, ${lerp(0, 430, fall)}px) scale(${lerp(1, .4, fall)})` }); else set(F, { transform: `scale(${lerp(.6, 1, clamp(fp))})` });
        const thump = prog(t, tp + .38, tp + .45) * (1 - prog(t, tp + .45, tp + .7)); set(P, { transform: `scale(${(pp > 0 ? lerp(.8, 1, clamp(pp)) : .8) * (1 + thump * .08)})` });
      };
    },

    // ===== dados: os números da paciente espalhados (caderno, planilha, memória) e um gráfico vazio com "?"
    // s.pontos [{onde: caderno|planilha|cabeca, rotulo, v, at, x, y}], s.tgraf, s.y
    dados(s, e) {
      const N = (s.pontos || []).map((p) => { const d = card(e, "dado " + p.onde, `<small>${p.rotulo}</small><b>${p.v}</b>`, p.x, p.y, p.onde === "cabeca" ? 330 : 300); return { ...p, el: d }; });
      const G = card(e, "graf", `<svg viewBox="0 0 800 420"><path class="ax" d="M 60 20 L 60 380 L 780 380"/><path class="ln" d="M 60 300 C 260 300, 340 120, 760 90"/></svg><b>?</b>`, 140, s.gy ?? 880, 800);
      const ln = $(".ln", G), q = $("b", G);
      return (t) => {
        N.forEach((p, i) => { const a = p.at ?? s.at + i * .4; pop(p.el, t, a, `rotate(${p.rot ?? (i % 2 ? 3 : -4)}deg)`, .5); });
        if (s.tgraf != null) { pop(G, t, s.tgraf, "", .9); const dl = prog(t, s.tgraf + .3, s.tgraf + 1.1, ease.inOut); ln.style.strokeDashoffset = (900 * (1 - dl * .45)).toFixed(0);
          set(q, { opacity: prog(t, s.tgraf + 1, s.tgraf + 1.3), transform: `scale(${lerp(1.6, 1, prog(t, s.tgraf + 1, s.tgraf + 1.3, ease.out))})` });
          N.forEach((p) => set(p.el, { filter: `blur(${prog(t, s.tgraf, s.tgraf + .5) * 3}px)` })); }
      };
    },

    // ===== repete: a mesma frase digitada de novo em documento novo; documentos empilham e o contador sobe
    // s.frase, s.vezes [t...], s.rotulo (cabeçalho do documento), s.y
    repete(s, e) {
      const y0 = s.y ?? 420, V = s.vezes || [s.at + .2];
      const D = V.map((a, i) => { const d = card(e, "rdoc", `<div class="mh"><i></i>${(s.rotulos && s.rotulos[i]) || s.rotulo || "Plano alimentar"}</div><div class="bar2" style="width:70%"></div><div class="bar2" style="width:52%"></div><p><span></span><u></u></p><div class="bar2" style="width:64%"></div>`, 130, y0, 820); return { a, el: d, sp: $("p span", d), cu: $("p u", d) }; });
      const ct = el("div", "mcount", ""); e.appendChild(ct); set(ct, { top: (y0 - 100) + "px" });
      return (t) => {
        const n = V.filter((a) => t >= a).length;
        D.forEach((d, i) => { const p = spring(t, d.a - .15, "settle"), above = n - 1 - i;
          set(d.el, { opacity: t >= d.a - .15 ? 1 : 0, zIndex: i + 1, transform: `translate(${lerp(700, 0, clamp(p)) - Math.max(0, above) * 26}px, ${-Math.max(0, above) * 34}px) rotate(${lerp(10, 0, clamp(p)) - Math.max(0, above) * 2.5}deg) scale(${1 - Math.max(0, above) * .04})`, filter: `brightness(${1 - Math.min(.5, Math.max(0, above) * .2)})` });
          txt(d.sp, typed((s.frases && s.frases[i]) || s.frase || "", t, d.a + .1, s.cps ?? (i === 0 ? 24 : 24 + i * 14))); set(d.cu, { opacity: i === n - 1 ? blink(t) : 0 }); });
        const last = V[n - 1] ?? -9, b = prog(t, last, last + .05) * (1 - prog(t, last + .1, last + .4));
        txt(ct, s.contador === false ? "" : n > 1 ? (s.rotuloContador || "de novo · {n}ª vez").replace("{n}", n) : ""); set(ct, { opacity: n > 1 && s.contador !== false ? 1 : 0, transform: `scale(${1 + b * .2})` });
      };
    },
  };
};

/* tique duplo do WhatsApp (cinza → azul quando lido) */
const TK = '<svg viewBox="0 0 18 12" width="30" height="20"><path d="M1 6.5l3.2 3.2L11 2.8M7 9.2l.6.6L15.9 1.6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>';
/* miniaturas de app desenhadas (sem marca de terceiros além do verde do WhatsApp, que é réplica) */
const APP = {
  agenda: () => `<div class="ag">${["Seg", "Ter", "Qua", "Qui", "Sex"].map((d, i) => `<div><small>${d}</small>${[0, 1, 2, 3].map((k) => `<i class="${(i + k) % 3 ? "on" : ""}"></i>`).join("")}</div>`).join("")}</div>`,
  // linhas opcionais: whatsapp [[texto, eu?], ...]; caderno, memoria e plano [texto, ...]
  whatsapp: (L) => `<div class="wz">${(L || [["Nutri, posso trocar?"], ["Te mandei os exames", 1], ["Confirma amanhã?"], ["Me manda o plano?", 1], ["Oi, nutri"]]).map(([m, me]) => `<p class="${me ? "me" : ""}">${m}</p>`).join("")}</div>`,
  caderno: (L) => `<div class="cd">${(L || ["Mariana · retorno", "ajustar lanche", "pedir vit. D", "não gosta de peixe", "treina de manhã"]).map((m) => `<p>${m}</p>`).join("")}</div>`,
  memoria: (L) => `<div class="mm">${(L || ["era leite ou queijo?", "almoço correndo", "intestino..."]).map((m, i) => `<p style="filter:blur(${[0, 2, 3.5, 1.5][i % 4]}px);opacity:${[.9, .6, .4, .7][i % 4]}">${m}</p>`).join("")}</div>`,
  plano: (L) => `<div class="pn">${(L || ["Café da manhã", "Lanche", "Almoço", "Lanche da tarde", "Jantar"]).map((m, i) => `<h6>${m}</h6><p class="${i % 2 ? "vz" : ""}" style="width:${[72, 46, 88, 54, 64][i % 5]}%"></p>`).join("")}</div>`,
  planilha: () => `<div class="pl">${Array.from({ length: 24 }, (_, i) => `<i>${i % 4 === 0 ? ["Peso", "Altura", "Cintura", "Gordura", "Data", "Meta"][i / 4] : i % 4 === 1 ? ["72", "1,65", "84", "31%", "set", "68"][(i - 1) / 4] : ""}</i>`).join("")}</div>`,
  pdf: () => `<div class="pf"><b>PDF</b><p></p><p></p><p style="width:60%"></p><p></p><p style="width:40%"></p></div>`,
  email: () => `<div class="em">${["Exames · laboratório", "Retorno da Bia", "Nota fiscal", "Agenda da semana"].map((m) => `<p><b></b>${m}</p>`).join("")}</div>`,
};
const PDFPAGE = `<div class="pp"><b>PLANO ALIMENTAR</b><small>Mariana Alves</small>${["Café da manhã", "Lanche da manhã", "Almoço", "Lanche da tarde", "Jantar", "Ceia"].map((r) => `<h6>${r}</h6><p></p><p style="width:70%"></p><p style="width:84%"></p>`).join("")}<h6>Substituições</h6><p></p><p style="width:60%"></p></div>`;
const GAL = ["var(--green-soft)", "var(--moss)", "var(--obj-pasta)", "var(--surface)", "var(--muted)", "var(--obj-madeira)", "var(--marca-texto)", "var(--border)"];
