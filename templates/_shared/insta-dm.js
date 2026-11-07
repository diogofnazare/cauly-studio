/* Réplica do direct do Instagram (tema claro) num celular realista: a nutri digita e envia a mensagem para a Cauly.
   Função pura de t. Usa a moldura do celular de templates/_shared/whatsapp.css (+ insta-dm.css) e os ícones de WA.icons.
   Requer engine/runtime.js, brand/tokens.css (--ig-*), whatsapp.js e whatsapp.css.

   const ph = IG.phone(parent, { x, y, w, base, contato: { nome: "Cauly", user: "caulyapp", logo: "brand/logo/cauly-logo-mark.png" },
                                 texto: "Quero testar", digita: [t0, t1], envia: t, hora: "10:42" });   // ph.el, ph.update(t)
   O teclado fica aberto (como no app, antes e depois do envio). */
(() => {
  const { prog, ease, lerp, set } = Cauly;
  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
  const svg = (w, h, body) => `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" fill="none">${body}</svg>`;
  const I = {
    back: svg(24, 24, '<path d="M15 4l-8 8 8 8" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'),
    call: svg(24, 24, '<path d="M6.6 3.5l2.6.4 1.3 4-2 1.6a12 12 0 006 6l1.6-2 4 1.3.4 2.6c.1.9-.6 1.7-1.5 1.7C10.6 19.1 4.9 13.4 4.9 5c0-.9.8-1.6 1.7-1.5z" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/>'),
    video: svg(26, 24, '<rect x="2" y="6" width="14" height="12" rx="3" stroke="currentColor" stroke-width="1.9"/><path d="M16.5 10.5l6-3.5v10l-6-3.5z" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/>'),
    cam: svg(20, 20, '<path d="M3.5 7h2.8l1.3-2h4.8l1.3 2h2.8a1 1 0 011 1v7.5a1 1 0 01-1 1h-13a1 1 0 01-1-1V8a1 1 0 011-1z" fill="currentColor"/><circle cx="10" cy="11.6" r="2.6" fill="var(--ig-cam)"/>'),
    mic: svg(22, 22, '<rect x="8" y="3" width="6" height="10" rx="3" stroke="currentColor" stroke-width="1.8"/><path d="M5 10.5a6 6 0 0012 0M11 16.5V20" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'),
    img: svg(22, 22, '<rect x="3" y="3" width="16" height="16" rx="4" stroke="currentColor" stroke-width="1.8"/><circle cx="8.5" cy="8.5" r="1.6" fill="currentColor"/><path d="M4 16l4.5-4.5 3.5 3.5 2.5-2.5L19 17" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'),
    stk: svg(22, 22, '<path d="M19 11.5A7.5 7.5 0 1111.5 4h4.5A3 3 0 0119 7z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M8.5 13.5c.8 1 1.8 1.5 3 1.5s2.2-.5 3-1.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'),
    bat: svg(26, 13, '<rect x=".8" y=".8" width="21" height="11.4" rx="3" stroke="currentColor" stroke-width="1.4" opacity=".5"/><rect x="2.6" y="2.6" width="14" height="7.8" rx="1.6" fill="currentColor"/><rect x="23" y="4.3" width="2" height="4.4" rx="1" fill="currentColor" opacity=".5"/>'),
  };
  const LINHAS = ["qwertyuiop", "asdfghjkl", "⇧zxcvbnm⌫", ["123", ",", " ", ".", "↵"]];

  function phone(parent, o) {
    const W = o.w || 600, B = Math.round(W * .021), K = (W - 2 * B) / 412, H = Math.round(892 * K + 2 * B), base = o.base ?? "../../";
    const P = el("div", "wa-phone"); P.dataset.ui = "1";
    set(P, { left: (o.x ?? (1080 - W) / 2) + "px", top: (o.y ?? 560) + "px", width: W + "px", height: H + "px" });
    P.appendChild(el("div", "wa-btn")); set(P.lastChild, { top: H * .2 + "px", height: H * .09 + "px" });
    const G = el("div", "wa-glass"); set(G, { left: B + "px", top: B + "px", width: W - 2 * B + "px", height: H - 2 * B + "px", background: "var(--ig-bg)" }); P.appendChild(G);
    const S = el("div", "wa-scr ig-scr"); set(S, { transform: `scale(${K})` }); G.appendChild(S);
    const W_ = (window.WA && WA.icons) || {};
    const sb = el("div", "wa-sb", `<span>${o.hora || "10:42"}</span><span class="ic">${W_.sig || ""}${W_.wifi || ""}${I.bat}</span>`); S.appendChild(sb); sb.dataset.safe = "livre";
    S.appendChild(el("div", "wa-cam"));
    const c = o.contato || {}, logo = c.logo ? `<img src="${base + c.logo}" alt="">` : "";
    S.appendChild(el("div", "ig-hd", `<span class="bk">${I.back}</span><div class="ig-av" style="width:34px;height:34px">${logo}</div>
      <div class="nm"><b>${c.nome || "Cauly"}</b><small>${c.user || "caulyapp"}</small></div><div class="ac">${I.call}${I.video}</div>`));
    const body = el("div", "ig-body"); S.appendChild(body);
    body.appendChild(el("div", "ig-intro", `<div class="ig-av" style="width:92px;height:92px">${logo}</div><b>${c.nome || "Cauly"}</b><small>${c.user || "caulyapp"} · Instagram</small><div class="vp">Ver perfil</div>`));
    const msgs = el("div", "ig-msgs"); body.appendChild(msgs);
    const bub = el("div", "ig-out", o.texto || "Quero testar"); msgs.appendChild(bub);
    const st = el("div", "ig-st", "Enviado"); msgs.appendChild(st);
    const inp = el("div", "ig-in", `<div class="cam">${I.cam}</div><div class="tx ph">Mensagem...</div><div class="r">${I.mic}${I.img}${I.stk}</div>`); body.appendChild(inp);
    const tx = inp.querySelector(".tx"), rr = inp.querySelector(".r"), ICR = rr.innerHTML;
    const kb = el("div", "ig-kb"); kb.dataset.safe = "livre"; S.appendChild(kb);
    const keys = {};
    LINHAS.forEach((ln) => { const r = el("div", "row"); [...(Array.isArray(ln) ? ln : ln)].forEach((ch) => {
      const big = ch.length > 1 || "⇧⌫↵".includes(ch), k = el("div", "ky" + (big ? " w" : "") + (ch === " " ? " sp" : ""), ch === " " ? "" : ch); r.appendChild(k); keys[ch] = k; }); kb.appendChild(r); });
    S.appendChild(el("div", "wa-nav", "<i></i>"));
    parent.appendChild(P);
    const T = o.texto || "Quero testar", [d0, d1] = o.digita || [1e9, 1e9], env = o.envia ?? 1e9, KBH = 4 * 55 + 38;
    let last = null;
    const update = (t) => {
      // texto digitado letra a letra, com a tecla acesa
      const n = t < d0 ? 0 : t >= env ? 0 : Math.min(T.length, Math.floor(prog(t, d0, d1, ease.linear) * T.length + (t >= d1 ? T.length : 0)));
      const key = n ? T[n - 1].toLowerCase() : null;
      const s = n ? T.slice(0, n) + "<i></i>" : "Mensagem...";
      if (s !== last) { tx.innerHTML = s; tx.classList.toggle("ph", !n); rr.innerHTML = n ? '<span class="env">Enviar</span>' : ICR; last = s; }
      Object.entries(keys).forEach(([ch, k]) => k.classList.toggle("on", ch === key && t < d1 + .05 && n > 0 && (t - (d0 + (n - 1) / T.length * (d1 - d0))) < .09));
      // envio: o balão nasce do campo, "Enviado" aparece embaixo
      const p = prog(t, env, env + .28), sp = t < env ? 0 : ease.out(p);
      set(bub, { opacity: t < env ? 0 : 1, transform: `translateY(${(1 - sp) * 40}px) scale(${lerp(.6, 1, sp)})` });
      set(st, { opacity: prog(t, env + .35, env + .55).toFixed(2) });
      bub.style.display = st.style.display = t < env ? "none" : "";
      // teclado aberto o tempo todo, como no app depois de tocar no campo (e depois do envio)
      set(body, { bottom: (24 + KBH) + "px" });
    };
    return { el: P, h: H, update };
  }
  window.IG = { phone };
})();
