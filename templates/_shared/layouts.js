/* Construtor de layouts — o MESMO desenho serve estático, carrossel e animado.
   build() monta o DOM; animate() aplica a coreografia de entrada a partir de t0.
   Para estático: animate(refs, 999) = estado final. */
(function () {
  const { rich, words, revealWords, prog, ease, spring, set, logo, lerp } = Cauly;

  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };

  // base = caminho até a raiz do repo a partir do template (ex.: "../../")
  function build(s, i, n, base, opts = {}) {
    const L = s.layout || "editorial";
    const photoLayouts = ["foto", "compara"];
    const root = el("div", `slide l-${L} ${s.theme || ""}`);
    if (photoLayouts.includes(L)) root.classList.add("on-photo");
    if (s.titlePos === "top") root.classList.add("title-top");
    if (s.dim) root.classList.add("dim"); // foto movimentada: desfoca e escurece para a frase respirar
    const R = { root, layout: L, words: [], photos: [], s };

    const photo = (src, host = root) => {
      const p = el("div", "photo"); p.style.backgroundImage = `url("${base}${src}")`;
      if (s.focus) p.style.backgroundPosition = s.focus;
      host.appendChild(p); R.photos.push(p); return p;
    };

    // fundo
    if (L === "foto") { photo(s.photo); root.appendChild(el("div", "scrim" + (s.titlePos === "top" ? " scrim-top" : ""))); }
    if (L === "foto-split") { const box = el("div", "photo-box"); root.appendChild(box); photo(s.photo, box); box.appendChild(el("div", "scrim scrim-top")); }
    if (L === "compara") {
      ["a", "b"].forEach((k, j) => {
        const h = el("div", "half " + k); root.appendChild(h); photo(s.photos[j], h); h.appendChild(el("div", "scrim"));
        const tag = el("div", "tag serif", `<span class="label">${s.labels?.[j] || (j ? "Depois" : "Antes")}</span>${rich(s.captions[j])}`); h.appendChild(tag);
        R["tag" + k] = tag;
      });
      R.divider = el("div", "divider"); root.appendChild(R.divider);
    }

    // topo: label + paginação
    const top = el("div", "top");
    top.appendChild(el("div", "label", s.label || ""));
    if (opts.pager && n > 1) top.appendChild(el("div", "pager", `${String(i + 1).padStart(2, "0")} / ${String(n).padStart(2, "0")}`));
    root.appendChild(top); R.top = top;

    // conteúdo por layout
    const add = (cls, html, anim = true) => { const e = el("div", cls, anim ? html : rich(html)); root.appendChild(e); if (anim) R.words.push(...words(e)); return e; };
    if (["editorial", "foto", "foto-split", "lista"].includes(L) && s.title) R.title = add("title serif", s.title.replace(/\n/g, " \n "));
    if (L === "cta") { R.wrap = el("div", "cta-wrap"); root.appendChild(R.wrap); const ti = el("div", "title serif", s.title.replace(/\n/g, " \n ")); R.wrap.appendChild(ti); R.title = ti; R.words.push(...words(ti)); }
    if (L === "editorial") { R.rule = el("div", "rule"); root.appendChild(R.rule); }
    if (s.body && ["editorial", "foto", "foto-split", "numero"].includes(L)) { R.body = el("div", "body", rich(s.body)); root.appendChild(R.body); }

    // detalhe: recorte fiel da interface (prova), num cartão, com título e legenda
    if (L === "detalhe") {
      R.title = add("title serif", s.title.replace(/\n/g, " \n "));
      const shot = el("div", "shot"); const img = el("img"); img.src = base + s.photo; img.alt = ""; shot.appendChild(img);
      root.appendChild(shot); R.shot = shot;
      if (s.body) { R.body = el("div", "body", rich(s.body)); root.appendChild(R.body); }
    }
    if (L === "conectada") {
      R.a = add("a serif", s.a.replace(/\n/g, " \n ")); R.b = add("b serif", s.b.replace(/\n/g, " \n "));
      if (s.photo) { root.insertBefore(el("div", "scrim full"), root.firstChild); photo(s.photo); root.insertBefore(R.photos[0], root.firstChild); root.classList.add("on-photo"); }
      const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg"); svg.setAttribute("class", "wire");
      svg.innerHTML = `<path d=""/><circle r="9" cx="0" cy="0"/>`; root.appendChild(svg); R.wire = svg;
    }
    if (L === "numero") {
      R.num = el("div", "num", `<span class="v">${s.number}</span><span class="unit">${s.unit || ""}</span>`); root.appendChild(R.num);
      if (s.title) R.title = add("title", s.title, false);
      if (s.source) root.appendChild(el("div", "source", s.source));
      if (s.example) { const t = el("div", "example-tag", "Exemplo"); t.style.right = "96px"; t.style.top = "300px"; root.appendChild(t); }
    }
    if (L === "lista") {
      const ol = el("ol"); (s.items || []).forEach((it, k) => ol.appendChild(el("li", "", `<span class="n">${String(k + 1).padStart(2, "0")}</span><span>${rich(it)}</span>`)));
      root.appendChild(ol); R.items = [...ol.children];
    }
    if (L === "cta") {
      if (s.cta) { R.cta = el("div", "cta", s.cta); R.wrap.appendChild(R.cta); }
      const lg = el("div", "logo-c"); root.appendChild(lg); logo(lg, base, s.theme === "dark" ? "light" : "dark"); R.logo = lg;
    }

    // rodapé: logo (exceto cta) + seta de "próximo" no carrossel
    const bottom = el("div", "bottom");
    if (L !== "cta" && opts.logo !== false) { const lg = el("div", "logo-s"); bottom.appendChild(lg); logo(lg, base, (s.theme === "dark" || root.classList.contains("on-photo")) ? "light" : "dark"); }
    else bottom.appendChild(el("div", "handle", s.handle || ""));
    if (opts.pager && i < n - 1) bottom.appendChild(el("div", "next", "→"));
    root.appendChild(bottom); R.bottom = bottom;
    if (L === "foto" || L === "compara") bottom.style.color = "#fff";
    if (L === "foto-split" || L === "lista" || L === "numero" || L === "editorial") { /* cor herdada */ }
    return R;
  }

  // posiciona o fio da frase conectada (depende do layout real → chamado após render)
  function wirePath(R, p) {
    if (!R.wire) return;
    const fr = R.root.getBoundingClientRect(), a = R.a.getBoundingClientRect(), b = R.b.getBoundingClientRect();
    const sc = fr.width / R.root.offsetWidth || 1;
    const x1 = (a.left - fr.left) / sc + 6, y1 = (a.bottom - fr.top) / sc + 40;
    const x2 = (b.right - fr.left) / sc - 6, y2 = (b.top - fr.top) / sc - 40;
    const path = R.wire.querySelector("path"), dot = R.wire.querySelector("circle");
    const d = `M ${x1} ${y1} C ${x1} ${(y1 + y2) / 2 + 60}, ${x2} ${(y1 + y2) / 2 - 60}, ${x2} ${y2}`;
    path.setAttribute("d", d);
    const L = path.getTotalLength(); path.style.strokeDasharray = L; path.style.strokeDashoffset = L * (1 - p);
    const pt = path.getPointAtLength(L * p); dot.setAttribute("cx", pt.x); dot.setAttribute("cy", pt.y);
    dot.style.opacity = p > 0.01 ? 1 : 0;
  }

  // coreografia de entrada (MOTION.md: stagger 0.09, máscara 0.8s, Ken Burns linear)
  function animate(R, t, t0 = 0, opts = {}) {
    const kb = opts.kenBurns ?? true;
    R.photos.forEach((p, k) => {
      const s = kb ? lerp(1.08, 1.0, prog(t, t0, t0 + 1.4, ease.out)) * lerp(1, 1.04, Cauly.clamp((t - t0) / 8)) : 1;
      set(p, { transform: `scale(${s})` });
    });
    set(R.top, { opacity: prog(t, t0 + 0.1, t0 + 0.6) });
    set(R.bottom, { opacity: prog(t, t0 + 0.5, t0 + 1.0) });
    if (R.rule) set(R.rule, { transform: `scaleX(${prog(t, t0 + 0.1, t0 + 0.9)})` });
    const tw = t0 + (R.layout === "foto" || R.layout === "foto-split" ? 0.35 : 0.15);
    if (R.layout === "conectada") {
      const aw = Cauly.$$(".w > span", R.a), bw = Cauly.$$(".w > span", R.b);
      revealWords(aw, t, tw); wirePath(R, prog(t, tw + 0.6, tw + 1.7, ease.inOut)); revealWords(bw, t, tw + 1.4);
    } else revealWords(R.words, t, tw);
    const after = tw + R.words.length * 0.09 + 0.3;
    if (R.body) set(R.body, { opacity: prog(t, after, after + 0.6), transform: `translateY(${(1 - prog(t, after, after + 0.6)) * 16}px)` });
    if (R.num) {
      const v = R.num.querySelector(".v"), target = parseFloat(String(R.s.number).replace(",", "."));
      const p = prog(t, t0 + 0.1, t0 + 1.4, ease.overshoot), dec = (String(R.s.number).split(/[.,]/)[1] || "").length;
      v.textContent = isNaN(target) ? R.s.number : (target * Math.min(p, 1)).toFixed(dec).replace(".", ",");
      set(R.num, { opacity: prog(t, t0, t0 + 0.4) });
      if (R.title) set(R.title, { opacity: prog(t, t0 + 1.0, t0 + 1.6), transform: `translateY(${(1 - prog(t, t0 + 1.0, t0 + 1.6)) * 16}px)` });
      if (R.body) set(R.body, { opacity: prog(t, t0 + 1.3, t0 + 1.9) });
    }
    (R.items || []).forEach((li, k) => { const p = spring(t, after + k * 0.22, "settle"); set(li, { opacity: Math.min(1, p * 1.4), transform: `translateY(${(1 - p) * 30}px)` }); });
    if (R.cta) { const p = spring(t, after + 0.1, "pop"); set(R.cta, { transform: `scale(${0.85 + 0.15 * p})`, opacity: Math.min(1, p * 1.5) }); }
    if (R.divider) set(R.divider, { transform: `scaleX(${prog(t, t0, t0 + 0.8, ease.inOut)})` });
    ["taga", "tagb"].forEach((k, j) => R[k] && set(R[k], { opacity: prog(t, t0 + 0.5 + j * 0.5, t0 + 1.1 + j * 0.5), transform: `translateY(${(1 - prog(t, t0 + 0.5 + j * 0.5, t0 + 1.1 + j * 0.5)) * 24}px)` }));
  }

  window.Layouts = { build, animate, wirePath };
})();
