/* ============================================================
   Diretor do demo da plataforma (16:9, 1920×1080).
   Tudo é função pura do tempo: seek(t) → tempo nominal g → estado
   de cada tela (ui.js) + câmera + cursor + transições.
   Tempos de cena são escritos em segundos nominais (NOM); a duração
   real de cada capítulo vem da narração (brief: "chapters").
   ============================================================ */
(async function () {
  const { clamp, lerp, ease, prog, inOut, spring } = Cauly;
  const U = UI;
  const BASE = "../../";

  const [exam, plan] = await Promise.all([
    fetch(BASE + "assets/demo/exam-biomarkers.json").then((r) => r.json()),
    fetch(BASE + "assets/demo/clinical-plan.json").then((r) => r.json()),
  ]);
  window.DEMO_EXAMS = exam.markers;
  window.DEMO_PLAN = plan;

  /* ---------- tempo: capítulos da narração ---------- */
  const NOM = [7, 18, 14, 10, 14, 9, 22, 29, 10, 9, 9];
  const D = await Cauly.loadData({ chapters: NOM, tail: 0, captions: false, cues: [] });
  const REAL = D.chapters.length === NOM.length ? D.chapters : NOM;
  const cum = (a) => a.reduce((o, x) => (o.push(o[o.length - 1] + x), o), [0]);
  const NS = cum(NOM), RS = cum(REAL);
  const TOTAL = RS[RS.length - 1] + (D.tail || 0);
  function G(t) {
    for (let i = 0; i < NOM.length; i++) if (t < RS[i + 1]) return NS[i] + (t - RS[i]) * (NOM[i] / REAL[i]);
    return NS[NOM.length] + (t - RS[NOM.length]);
  }
  function Tof(g) {
    for (let i = 0; i < NOM.length; i++) if (g < NS[i + 1]) return RS[i] + (g - NS[i]) * (REAL[i] / NOM[i]);
    return RS[NOM.length] + (g - NS[NOM.length]);
  }

  /* ---------- helpers ---------- */
  const P = (g, a, d = 0.4, e = ease.out) => prog(g, a, a + d, e);
  const Win = (g, a, b, f = 0.25) => (g < a || g > b ? 0 : inOut(g, a, a + f, b - f, b));
  const typed = (g, a, b, s) => s.slice(0, Math.round(s.length * clamp((g - a) / (b - a))));
  const between = (g, a, b) => g >= a && g < b;
  const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;");

  /* ---------- palco ---------- */
  const SW = 1920, SH = 1080, S0 = 1.04, SCX = 960, SCY = 562;
  const frame = document.getElementById("frame");
  const $ = (id) => document.getElementById(id);
  const last = new Map();
  function paint(el, html) { if (last.get(el) !== html) { el.innerHTML = html; last.set(el, html); } }

  const CURSOR_SVG = `<svg width="24" height="30" viewBox="0 0 24 30"><path d="M2 2 L2 24 L8 18.5 L12.2 27.5 L16 25.8 L11.9 17 L19.5 17 Z"/></svg>`;
  const layers = {};
  function layer(id) {
    if (layers[id]) return layers[id];
    const el = document.createElement("div"); el.className = "lay"; el.style.display = "none";
    el.innerHTML = `<div class="world"><div class="win"><div class="scr"></div></div><div class="cur">${CURSOR_SVG}<div class="ring"></div></div></div>`;
    $("layers").appendChild(el);
    return (layers[id] = { el, world: el.querySelector(".world"), scr: el.querySelector(".scr"), cur: el.querySelector(".cur"), ring: el.querySelector(".ring"), win: el.querySelector(".win") });
  }

  /* ---------- câmera: [início, duração, z, cx, cy] (sem sobreposição) ---------- */
  function cam(keys, g) {
    let c = { z: keys[0][2], x: keys[0][3], y: keys[0][4] };
    for (const [at, d, z, x, y] of keys) {
      if (g < at) break;
      const p = ease.inOut(clamp(d > 0 ? (g - at) / d : 1));
      c = { z: lerp(c.z, z, p), x: lerp(c.x, x, p), y: lerp(c.y, y, p) };
      if (p < 1) break;
    }
    return c;
  }
  const camT = (c) => { const s = S0 * c.z; return `translate(${SCX - c.x * s}px,${SCY - c.y * s}px) scale(${s})`; };

  /* ---------- cursor: [chega, x, y, clica] ---------- */
  function cursorAt(keys, g) {
    let i = 0; while (i < keys.length - 1 && keys[i + 1][0] <= g) i++;
    const k = keys[i];
    if (g < k[0] || i === keys.length - 1) return { x: k[1], y: k[2], k, i };
    const n = keys[i + 1];
    const dist = Math.hypot(n[1] - k[1], n[2] - k[2]);
    const travel = clamp(dist / 1500 + 0.28, 0.32, 0.75);
    const st = Math.max(k[0] + 0.12, n[0] - travel);
    const p = ease.inOut(clamp((g - st) / (n[0] - st)));
    // arco leve, como mão humana
    const arc = Math.sin(p * Math.PI) * Math.min(40, dist * 0.06);
    return { x: lerp(k[1], n[1], p), y: lerp(k[2], n[2], p) - arc, k, i };
  }
  function drawCursor(L, keys, g, vis) {
    if (vis <= 0) { L.cur.style.opacity = 0; return; }
    const c = cursorAt(keys, g);
    let press = 0, ring = null;
    for (const k of keys) {
      if (!k[3]) continue;
      press = Math.max(press, Win(g, k[0] - 0.08, k[0] + 0.14, 0.07));
      if (g >= k[0] && g < k[0] + 0.5) ring = (g - k[0]) / 0.5;
    }
    L.cur.style.opacity = vis;
    L.cur.style.transform = `translate(${c.x - 3}px,${c.y - 2}px) scale(${1 - 0.14 * press})`;
    L.ring.style.opacity = ring == null ? 0 : 0.9 * (1 - ring);
    L.ring.style.transform = `translate(3px,2px) scale(${ring == null ? 0.4 : 0.4 + 1.3 * ease.out(ring)})`;
  }

  /* ================= CENA 1 · WhatsApp (g 2.2 → 44.4) ================= */
  const M = U.MSG;
  const WA_MSGS = [
    { id: "hello", text: M.hello, sent: false, time: "09:12", at: 3.0 },
    { id: "request", text: M.request, sent: true, time: "09:13", at: 11.3 },
    { id: "reply", text: M.reply, sent: false, time: "09:14", at: 12.3 },
    { id: "booking", text: M.booking, sent: false, time: "09:15", at: 25.2 },
    { id: "offer", text: M.offer, sent: true, time: "09:16", at: 27.25 },
    { id: "thanks", text: M.thanks, sent: false, time: "09:16", at: 32.0 },
    { id: "exam", text: M.exam, sent: true, time: "09:18", at: 41.05 },
    { id: "examReply", text: M.examReply, sent: false, time: "09:20", at: 41.8, pdf: true },
  ];
  const DRAFTS = [[9.2, 9.35, 10.9, 11.2, M.request], [25.9, 26.05, 26.9, 27.15, M.offer], [39.3, 39.45, 40.7, 40.95, M.exam]];
  const FIELDS = [["fullName", 13.6, 1], ["preferredName", 14.3, 2], ["email", 15.0, 3], ["phone", 15.7, 4], ["birthDate", 16.4, 5], ["sex", 17.1, 6], ["cpf", 18.2, 7]];
  function waState(g) {
    const msgs = WA_MSGS.map((m) => ({ ...m, p: P(g, m.at, 0.45) }));
    const shown = msgs.filter((m) => m.p > 0);
    const lastM = shown[shown.length - 1];
    let draft = "", focused = false;
    for (const [c, a, b, send, txt] of DRAFTS) if (between(g, c, send)) { focused = true; draft = typed(g, a, b, txt); }
    const panelP = P(g, 7.95, 0.5, ease.inOut);
    const panel = g < 13.1 ? "unregistered" : g < 20.2 ? "form" : "linked";
    const values = {}; let focus = null, mark = null;
    for (const [k, c, line] of FIELDS) {
      if (k === "sex") { if (g >= 17.6) values.sex = U.P.sex; }
      else if (g >= c + 0.1) values[k] = typed(g, c + 0.1, c + 0.55, U.P[k]);
      const until = k === "sex" ? 17.75 : c + 0.7;
      if (between(g, c, until) && k !== "sex") focus = k;
      if (between(g, c - 0.15, until + 0.2)) mark = { msg: "reply", line, on: Win(g, c - 0.15, until + 0.2, 0.15) };
    }
    return {
      msgs, draft, focused, panelP, panel,
      form: { values, focus, sexOpen: between(g, 17.1, 17.6), sexHover: g >= 17.4, saving: between(g, 19.4, 20.2) },
      scheduled: g >= 31.25, taskMode: between(g, 34.0, 38.6),
      latest: lastM ? [lastM.time, lastM.text.split("\n")[0]] : ["", ""],
      mark, linkPop: Win(g, 20.2, 21.0, 0.3), nextHl: Win(g, 31.6, 33.6, 0.3), justLinked: P(g, 20.3, 0.4),
    };
  }
  function waHTML(g) {
    let h = U.BrowserBar("app.cauly.co/atendimento") + U.AppHeader("Atendimento") + U.WhatsApp(waState(g));
    if (between(g, 27.8, 31.6)) {
      const op = P(g, 27.85, 0.3) * (1 - P(g, 31.25, 0.3));
      h += g < 29.0 ? U.ScheduleModal({ step: "month", op, dayHl: g >= 28.55 })
        : U.ScheduleModal({ step: "new", op, hourOpen: between(g, 29.7, 30.2), hour10: g >= 30.2, saving: between(g, 30.9, 31.25) });
    }
    const dp = P(g, 34.0, 0.45) * (1 - P(g, 38.4, 0.35, ease.inOut));
    if (dp > 0) h += U.TasksDrawer({ p: dp, assigned: g >= 34.9, hl: [Win(g, 35.5, 37.4, 0.3), Win(g, 36.3, 38.2, 0.3)] });
    return h;
  }
  const WA_CAM = [[0, 0, 2.6, 734, 268], [3.7, 2.6, 1, 800, 430], [12.4, 1.0, 1.3, 1060, 520], [19.9, 0.9, 1.3, 1300, 430], [23.4, 1.2, 1, 800, 430],
    [27.7, 0.6, 1.06, 800, 445], [31.35, 0.6, 1.3, 1300, 400], [33.5, 0.7, 1.3, 700, 470], [38.4, 0.6, 1, 800, 430],
    [41.9, 0.9, 1.7, 650, 720], [43.0, 0.7, 1, 800, 430]];
  const WA_CUR = [[6.8, 1100, 560, 0], [7.9, 1581, 507, 1], [9.2, 650, 818, 1], [11.2, 1107, 826, 1], [13.0, 1370, 337, 1],
    [13.6, 1350, 278, 1], [14.3, 1350, 350, 1], [15.0, 1350, 422, 1], [15.7, 1350, 494, 1], [16.4, 1350, 566, 1], [17.1, 1350, 638, 1], [17.6, 1350, 706, 1], [18.2, 1350, 760, 1], [19.4, 1360, 828, 1],
    [21.0, 1180, 600, 0], [25.9, 650, 818, 1], [27.15, 1107, 826, 1], [27.8, 570, 826, 1], [28.55, 710, 518, 1], [29.7, 623, 431, 1], [30.2, 616, 530, 1], [30.9, 998, 656, 1],
    [32.3, 1000, 600, 0], [34.0, 38, 342, 1], [34.9, 291, 238, 1], [35.6, 250, 440, 0], [36.4, 250, 640, 0], [38.3, 497, 131, 1],
    [39.3, 650, 818, 1], [40.95, 1107, 826, 1], [41.9, 980, 560, 0], [43.9, 582, 68, 1]];

  /* ================= CENA 2 · Início (g 44.0 → 49.0) ================= */
  const homeHTML = (g) => U.BrowserBar("app.cauly.co") + U.AppHeader("Início") + U.Home({ hlA: Math.max(Win(g, 45.3, 47.3, 0.3), Win(g, 47.7, 48.6, 0.15)), hlB: Win(g, 45.9, 47.6, 0.3) });
  const HOME_CAM = [[44, 0, 1, 800, 430], [47.95, 0.75, 1.6, 539, 587]];
  const HOME_CUR = [[44.0, 582, 68, 0], [45.4, 760, 560, 0], [46.3, 1038, 590, 0], [48.2, 539, 587, 1]];

  /* ================= CENA 3 · ficha, exames, consulta, prescrição (g 48.5 → 133) ================= */
  const SEG_AT = [76.0, 76.9, 78.0, 78.9, 80.0, 80.9, 81.9, 82.8];
  const SECS = [[75.4, 0], [76.0, 1], [76.9, 4], [78.0, 480], [78.9, 484], [80.0, 1500], [80.9, 1505], [81.9, 2350], [82.8, 2354], [84.3, 2398]];
  const pw = (g, pts) => { if (g <= pts[0][0]) return pts[0][1]; for (let i = 1; i < pts.length; i++) if (g < pts[i][0]) return lerp(pts[i - 1][1], pts[i][1], (g - pts[i - 1][0]) / (pts[i][0] - pts[i - 1][0])); return pts[pts.length - 1][1]; };
  const FOOD_Q = ["Pão integral", "Ovo cozido", "Mamão"];
  const FB = (i) => 101.7 + 2.0 * i;

  function sidebar(g) {
    if (g < 63.6) return { state: "empty" };
    if (g < 64.6) return { state: "empty", loading: true };
    if (g < 85.4) return { state: "initial", reveal: P(g, 64.6, 1.8, ease.inOut) };
    if (g < 86.0) return { state: "initial", loading: true };
    return { state: "updated", reveal: P(g, 86.0, 1.1, ease.inOut), hl: { "Hábitos": 0.9 * Win(g, 88.3, 90.6, 0.3), "Alergias": 0.9 * Win(g, 89.5, 92.0, 0.3), "Tolerância alimentar": 0.9 * Win(g, 90.7, 93.0, 0.3) } };
  }
  function examsState(g) {
    if (g < 50.7) return { phase: "empty" };
    if (g < 51.25) return { phase: "menu", menuHl: g >= 51.0 };
    if (g < 52.5) return { phase: "picker", pdfIn: P(g, 51.35, 0.5), pick: g >= 52.0 };
    if (g < 53.3) return { phase: "queue", modalOp: P(g, 52.5, 0.3) };
    if (g < 55.7) return { phase: "processing", prog: ease.inOut(clamp((g - 53.4) / 2.2)) };
    if (g < 60.8) {
      const x = ease.inOut(clamp((g - 56.4) / 3.4));
      return { phase: "review", scroll: 644 * x, rowHl: g > 56.2 && g < 59.9 ? Math.min(19, Math.round((644 * x + 120) / 46)) : null, confirmHl: Win(g, 59.9, 60.6, 0.2), modalOp: 1 - P(g, 60.5, 0.3) };
    }
    return { phase: "saved", toast: Win(g, 60.9, 62.7, 0.3), scroll: 200 * ease.inOut(clamp((g - 61.4) / 1.2)) };
  }
  function fichaMode(g) {
    if (between(g, 101.3, 110.45)) return "meal";
    if (between(g, 110.45, 113.3)) return "plan";
    if (between(g, 113.8, 119.6)) return "supl";
    return "patient";
  }
  function fichaHTML(g, opt = {}) {
    let h = U.BrowserBar("app.cauly.co/pacientes/mariana-alves") + U.AppHeader("Pacientes", opt.account || 0);
    const mode = fichaMode(g);
    if (mode === "patient") {
      const tab = g < 50.0 ? "Visão Geral" : g < 62.9 ? "Exames" : g < 94.2 ? "Visão Geral" : "Prescrições";
      const recL = between(g, 74.3, 94.0);
      h += U.ClinicalSidebar(sidebar(g));
      h += U.PatientTop(tab, recL, g >= 74.3, Win(g, 73.6, 74.4, 0.2));
      if (tab === "Exames") h += U.Exams(examsState(g));
      else if (tab === "Visão Geral") h += U.Overview(recL, g >= 85.2, Win(g, 72.1, 73.8, 0.3));
      else {
        h += U.PrescriptionHub(g >= 121.9, { calcHl: Win(g, 94.6, 95.1, 0.15), editHl: Win(g, 100.95, 101.35, 0.12), ativarHl: Win(g, 119.75, 120.2, 0.12), activePop: Win(g, 121.9, 122.7, 0.3) });
        if (between(g, 94.95, 100.85)) h += U.EnergyModal({
          op: P(g, 94.95, 0.3) * (1 - P(g, 100.6, 0.25)), protoOpen: between(g, 95.8, 96.6), protoHover: g >= 96.3, mifflin: g >= 96.6,
          rollA: P(g, 96.7, 0.7, ease.inOut), factorOpen: between(g, 97.8, 98.6), factorHover: g >= 98.3, factor155: g >= 98.6,
          rollB: P(g, 98.7, 0.8, ease.inOut), metaPop: Win(g, 99.5, 100.3, 0.3) });
        if (between(g, 120.15, 121.9)) h += U.PublishModal({ op: P(g, 120.15, 0.3) * (1 - P(g, 121.6, 0.3)), supl: g >= 120.9, goHl: Win(g, 121.3, 121.7, 0.12) });
      }
      if (between(g, 74.3, 94.0) || between(g, 93.6, 94.0)) {
        const secs = pw(g, SECS);
        h += U.RecordingPanel({ slide: P(g, 74.3, 0.5) * (1 - P(g, 93.6, 0.4, ease.inOut)), rec: g >= 75.4, transcript: g >= 75.9, segP: SEG_AT.map((a) => clamp((g - a) / 1.25)),
          secs: g >= 85.2 ? 2398 : secs, processing: between(g, 84.3, 85.2), finished: g >= 85.2, wave: g });
      }
      // fontes do contexto voando para o Resumo clínico
      if (between(g, 63.7, 64.8)) {
        const chip = (txt, ic, x0, y0, d) => { const p = ease.inOut(clamp((g - 63.7 - d) / 0.8)); const op = Math.min(P(g, 63.7 + d, 0.15), 1 - P(g, 64.45 + d, 0.2)); return `<div style="position:absolute;left:${lerp(x0, 120, p)}px;top:${lerp(y0, 330, p)}px;z-index:60;opacity:${op};transform:scale(${1 - 0.25 * p})">${U.Pill(ic + txt, "font-size:13px;padding:8px 13px;background:#fff;border:1px solid " + U.C.border + ";box-shadow:0 8px 20px #0000001a")}</div>`; };
        h += chip("WhatsApp", U.WA_LOGO.replace(/29/g, "16"), 820, 380, 0) + chip("Exames_Mariana.pdf", U.I("file-text", 15, U.C.moss), 760, 560, 0.08);
      }
    } else {
      h += U.SideStub();
      if (mode === "meal" || mode === "plan") {
        h += U.EditorHeader(false, g >= 107.7);
        if (mode === "meal") {
          let rows = 0, query = "", searchOpen = false, idx = 0, qtyFocus = null; const qty = [];
          for (let i = 0; i < 3; i++) {
            const b = FB(i);
            if (g >= b + 0.9) rows = i + 1;
            if (between(g, b, b + 0.9)) { query = typed(g, b + 0.1, b + 0.55, FOOD_Q[i]); searchOpen = g >= b + 0.6; idx = i; }
            if (between(g, b + 1.3, b + 1.9)) qtyFocus = i;
            qty[i] = g >= b + 1.6;
          }
          h += U.MealEditor({ rows, qty, query, searchOpen, idx, qtyFocus, modelOpen: between(g, 108.65, 110.45), modelOp: P(g, 108.65, 0.3) * (1 - P(g, 110.2, 0.25)),
            modelHl: Win(g, 109.3, 110.3, 0.2), modelLoading: between(g, 109.7, 110.45), spin: (g - 109) * 720 });
        } else h += U.CompletePlan(560 * ease.inOut(clamp((g - 110.9) / 2.2)));
      } else {
        const sup = plan.supplement;
        h += U.EditorHeader(true, g >= 119);
        h += U.Supplements({ query: g < 115.3 ? typed(g, 114.4, 114.9, "creatina") : "", resultOpen: between(g, 114.9, 115.3), resultHl: g >= 115.15, selected: g >= 115.3,
          edit: between(g, 115.8, 119.15), editOp: P(g, 115.85, 0.25) * (1 - P(g, 118.9, 0.25)), posology: typed(g, 116.2, 116.9, sup.posology), focus: between(g, 116.1, 117) ? "pos" : between(g, 117.9, 118.7) ? "notes" : null,
          uploading: between(g, 117.1, 117.6), uploaded: P(g, 117.6, 0.3), notes: typed(g, 118, 118.6, sup.notes), saveHl: Win(g, 118.65, 119, 0.1), saved: g >= 119, toast: Win(g, 119.1, 120.3, 0.25) });
      }
    }
    if (between(g, 100.7, 102.0)) h += U.Toast("Cálculo energético salvo", "", Win(g, 100.7, 102.0, 0.25));
    if (g >= 121.9) h += U.Toast("Prescrição ativada", "Disponível no portal da paciente", Win(g, 121.9, 124.1, 0.3));
    return h;
  }
  const FICHA_CAM = [[48.5, 0, 1.12, 700, 470], [48.6, 0.8, 1, 800, 430],
    [53.4, 0.6, 1.22, 800, 430], [55.6, 0.5, 1.18, 800, 470], [60.5, 0.6, 1, 800, 430],
    [63.9, 0.9, 1.55, 520, 470], [70.4, 0.9, 1, 800, 430],
    [72.0, 0.9, 1.45, 660, 446], [73.5, 0.6, 1, 800, 430],
    [75.6, 0.9, 1.5, 990, 470], [85.0, 0.9, 1.5, 520, 505], [93.0, 0.6, 1, 800, 430],
    [95.5, 0.7, 1.2, 800, 470], [98.4, 0.6, 1.4, 1080, 420], [100.3, 0.5, 1, 800, 430],
    [101.5, 0.6, 1.18, 950, 470], [107.6, 0.5, 1, 800, 430],
    [110.7, 0.5, 1.08, 900, 470], [113.1, 0.4, 1, 800, 430],
    [114.1, 0.5, 1.2, 950, 430], [119.3, 0.5, 1, 800, 430],
    [120.2, 0.5, 1.1, 800, 460], [121.8, 0.6, 1.25, 1150, 500], [123.1, 0.8, 0.94, 800, 430]];
  const FICHA_CUR = [[48.6, 539, 587, 0], [50.0, 996, 233, 1], [50.7, 931, 621, 1], [51.25, 950, 671, 1], [52.0, 760, 341, 1], [52.5, 1054, 632, 1], [53.3, 1178, 471, 1],
    [56.4, 706, 487, 0], [59.6, 900, 640, 0], [60.3, 1208, 684, 1], [62.9, 666, 233, 1], [63.6, 149, 357, 1], [66.0, 420, 560, 0],
    [73.9, 1100, 420, 0], [74.3, 1442, 157, 1], [75.4, 1543, 196, 1], [77.0, 1250, 640, 0], [84.3, 1540, 196, 1], [86.4, 640, 560, 0],
    [94.2, 792, 233, 1], [94.95, 1316, 296, 1], [95.8, 656, 508, 1], [96.6, 600, 594, 1], [97.8, 656, 586, 1], [98.6, 610, 708, 1], [100.5, 1212, 773, 1],
    [101.25, 1431, 383, 1],
    ...[0, 1, 2].flatMap((i) => [[FB(i), 596, 369 + 58 * i, 1], [FB(i) + 0.9, 665, 436 + 58 * i, 1], [FB(i) + 1.3, 744, 424 + 58 * i, 1]]),
    [108.65, 804, 664, 1], [109.6, 760, 470, 1], [111.7, 1100, 600, 0], [113.3, 367, 128, 1], [113.7, 587, 296, 1],
    [114.3, 770, 287, 1], [115.3, 700, 338, 1], [115.8, 1347, 373, 1], [117.1, 644, 465, 1], [117.9, 760, 580, 1], [118.8, 966, 651, 1], [119.6, 367, 128, 1],
    [120.1, 1505, 383, 1], [120.9, 474, 475, 1], [121.5, 1044, 597, 1], [122.5, 1200, 620, 0]];

  /* ================= CENA 4 · portal da paciente (g 123 → 133) ================= */
  const PHONE_TAPS = [[124.6, 205, 268], [126.0, 205, 349], [128.6, 222, 152]];
  function phoneState(g) {
    if (g >= 128.6) return { tab: "Suplementos", open: null, scroll: 0 };
    return { tab: "Refeições", open: g >= 126.0 ? "lunch" : g >= 124.6 ? "breakfast" : null, scroll: 0 };
  }

  /* ================= CENA 5 · Meu Negócio (g 132.8 → 146) ================= */
  function bizHTML(g) {
    if (g < 134.2) return fichaHTML(124.6, { account: P(g, 133.65, 0.25) });
    const finance = between(g, 137.3, 141.0);
    const paid = g >= 138.7;
    const addr = finance ? "app.cauly.co/financeiro/cobrancas" + (paid ? "?status=RECEIVED" : "") : "app.cauly.co/admin";
    const bars = g < 137.3 ? P(g, 134.4, 1.4, ease.inOut) : P(g, 141.1, 0.9, ease.inOut);
    const scroll = g < 137.3 ? ease.inOut(clamp((g - 135.8) / 1.2)) : 0;
    return U.BrowserBar(addr, true) + U.AppHeader("Pacientes") + U.Business({ finance, filterOpen: between(g, 138.0, 138.7), filterHover: g >= 138.45, paid, rowHl: Win(g, 139.0, 140.7, 0.3), scroll, bars });
  }
  // mosaico final: o painel vira o 6º quadro
  const TILE = { w: 528, h: 284, s: 0.33 };
  const TILES = [[396, 390], [960, 390], [1524, 390], [396, 710], [960, 710], [1524, 710]];
  const zT = TILE.s / S0, bizT = TILES[5];
  const BIZ_CAM = [[132.8, 0, 1, 800, 430], [137.4, 0.6, 1.12, 900, 470], [140.8, 0.6, 1, 800, 430],
    [142.0, 1.3, zT, 800 - (bizT[0] - SCX) / TILE.s, 430 - (bizT[1] - SCY) / TILE.s]];
  const BIZ_CUR = [[133.4, 1200, 300, 0], [133.6, 1557, 68, 1], [134.2, 1409, 214, 1], [135.5, 900, 600, 0], [137.3, 108, 836, 1], [138.0, 1450, 423, 1], [138.7, 1449, 597, 1], [139.4, 900, 560, 0], [141.0, 128, 195, 1]];

  /* ---------- trilho de capítulos, rodapé ---------- */
  const RAIL = [["Atendimento", 3.5, 49], ["Exames", 49, 63], ["Consulta", 63, 94], ["Prescrição", 94, 123], ["Portal", 123, 133], ["Gestão", 133, 142]];
  function hud(g) {
    const vis = Win(g, 3.4, 142.0, 0.5);
    if (vis <= 0) return "";
    const pills = RAIL.map(([t, a, b]) => {
      const on = g >= a && g < b, done = g >= b, p = clamp((g - a) / (b - a));
      return `<div style="position:relative;overflow:hidden;height:34px;padding:0 16px;display:flex;align-items:center;border-radius:20px;font:500 15px var(--sans);color:${on ? "#fff" : done ? "var(--ui-ink)" : "var(--ui-muted)"};background:${on ? "var(--moss)" : "transparent"}">${on ? `<div style="position:absolute;left:0;top:0;bottom:0;width:${p * 100}%;background:rgba(255,255,255,.14)"></div>` : ""}<span style="position:relative">${t}</span></div>`;
    }).join("");
    return `<div style="position:absolute;left:50%;top:22px;transform:translateX(-50%) translateY(${(1 - vis) * -12}px);opacity:${vis};display:flex;gap:4px;padding:5px;border-radius:24px;background:rgba(255,255,255,.92);box-shadow:0 6px 24px rgba(33,37,31,.10),0 0 0 1px var(--ui-border)">${pills}</div>` +
      `<div style="position:absolute;left:46px;bottom:22px;opacity:${0.9 * vis};font:500 14px var(--sans);letter-spacing:.02em;color:var(--muted)">Demonstração com paciente fictícia · tempos acelerados</div>` +
      `<div style="position:absolute;right:46px;bottom:18px;opacity:${vis};display:flex;align-items:center;gap:7px"><img src="${BASE}brand/logo/cauly-logo-mark.png" style="width:20px;height:20px;object-fit:contain"><span style="font-family:var(--serif);font-size:21px">Cauly</span></div>`;
  }

  /* ---------- abertura e fechamento ---------- */
  function titleHTML(g) {
    if (g > 3.2) return "";
    const out = P(g, 2.25, 0.6, ease.in);
    const words = ["Todo", "atendimento", "começa", "<br>", "com", "uma", "conversa."];
    let i = 0;
    const w = words.map((x) => { if (x === "<br>") return x; const p = P(g, 0.3 + i++ * 0.09, 0.8); return `<span style="display:inline-block;overflow:hidden;vertical-align:bottom;padding-bottom:.08em"><span style="display:inline-block;transform:translateY(${(1 - p) * 110}%)">${x}</span></span>`; }).join(" ");
    return `<div style="position:absolute;left:0;right:0;top:330px;text-align:center;opacity:${1 - out};transform:translateY(${-40 * out}px)">` +
      `<div style="font:600 20px var(--sans);letter-spacing:.2em;text-transform:uppercase;color:var(--moss);opacity:${P(g, 0.1, 0.6)}">Demonstração da plataforma</div>` +
      `<div class="serif" style="font-size:104px;line-height:1.04;color:var(--ink);margin-top:28px">${w}</div></div>`;
  }
  function endHTML(g) {
    if (g < 145.9) return "";
    const a = (d) => P(g, 145.9 + d, 0.8);
    const y = (d) => `opacity:${a(d)};transform:translateY(${(1 - a(d)) * 26}px)`;
    return `<div style="position:absolute;inset:0;background:var(--paper);opacity:${P(g, 145.7, 0.5)}"></div><div style="position:absolute;left:0;right:0;top:300px;text-align:center">` +
      `<div style="${y(0)};display:inline-flex;align-items:center;gap:12px"><img src="${BASE}brand/logo/cauly-logo-mark.png" style="width:52px;height:52px;object-fit:contain"><span style="font-family:var(--serif);font-size:62px;line-height:1">Cauly</span></div>` +
      `<div class="serif" style="${y(0.25)};font-size:96px;line-height:1.05;margin-top:46px">Seu próximo atendimento<br>começa aqui.</div>` +
      `<div style="${y(0.6)};margin-top:46px;font:600 32px var(--sans);color:var(--moss)">Teste a Cauly em cauly.co</div>` +
      `<div style="${y(0.8)};margin-top:16px;font:500 22px var(--sans);color:var(--muted)">Para estudantes e profissionais de Nutrição</div></div>`;
  }
  let tilesHTML = null;
  function mosaicTiles() {
    if (tilesHTML) return tilesHTML;
    const scr = [waHTML(24.0), fichaHTML(58.2), fichaHTML(86.0), fichaHTML(111.3), null];
    tilesHTML = scr.map((s) => s == null
      ? `<div class="in" style="background:var(--surface)"><div style="position:absolute;left:595px;top:35px;transform:scale(.99)">${U.Phone({ tab: "Refeições", open: "breakfast", scroll: 0 })}</div></div>`
      : `<div class="in">${s}</div>`);
    return tilesHTML;
  }
  function mosaicHTML(g) {
    if (g < 142.2 || g > 146.4) return "";
    const tiles = mosaicTiles();
    const out = P(g, 145.5, 0.7, ease.in);
    const grow = lerp(1, 1.035, clamp((g - 142.2) / 3.3)) + 0.06 * out;
    return `<div style="position:absolute;inset:0;transform-origin:${SCX}px ${SCY}px;transform:scale(${grow});opacity:${1 - out}">` + tiles.map((t, i) => {
      const [cx, cy] = TILES[i], p = P(g, 142.3 + i * 0.12, 0.9);
      const dx = (cx - SCX) * 0.5 * (1 - p), dy = (cy - SCY) * 0.6 * (1 - p) + 60 * (1 - p);
      return `<div class="tile" style="left:${cx - TILE.w / 2}px;top:${cy - TILE.h / 2}px;opacity:${p};transform:translate(${dx}px,${dy}px) scale(${0.92 + 0.08 * p})">${t}</div>`;
    }).join("") + `</div>`;
  }
  function wipeHTML(g) {
    if (g < 132.4 || g > 133.6) return "";
    const pin = P(g, 132.45, 0.45, ease.in), pout = P(g, 133.05, 0.5, ease.out);
    const x = g < 133.05 ? (pin - 1) * 2100 : pout * 2100;
    return `<div style="position:absolute;top:-40px;bottom:-40px;left:-90px;width:2100px;transform:translateX(${x}px) skewX(-8deg);background:var(--moss);display:flex;align-items:center;justify-content:center"><span class="serif" style="transform:skewX(8deg);color:#fff;font-size:92px">Gestão</span></div>`;
  }
  function phoneLayer(g) {
    if (g < 122.9 || g > 133.2) return { html: "", dim: 0 };
    const enter = spring(g, 123.0, "calm");
    const st = phoneState(g);
    // toque
    let tap = "";
    for (const [at, x, y] of PHONE_TAPS) {
      const v = Win(g, at - 0.45, at + 0.35, 0.15);
      if (v > 0) { const r = clamp((g - at) / 0.45); tap += `<div style="position:absolute;left:${x - 22}px;top:${y - 22}px;width:44px;height:44px;border-radius:50%;background:rgba(33,37,31,.22);opacity:${v};transform:scale(${g < at ? 1 : 1 - 0.2 * Math.sin(r * Math.PI)})"></div>` + (g >= at && r < 1 ? `<div style="position:absolute;left:${x - 22}px;top:${y - 22}px;width:44px;height:44px;border-radius:50%;border:2px solid var(--moss);opacity:${1 - r};transform:scale(${1 + r})"></div>` : ""); }
    }
    const s = 1.16, w = 410 * s, h = 790 * s;
    const html = `<div style="position:absolute;left:${SCX - w / 2}px;top:${SCY - h / 2 + 8}px;width:410px;height:790px;transform-origin:0 0;transform:translateY(${(1 - enter) * 900}px) scale(${s})">${U.Phone(st)}<div style="position:absolute;inset:0">${tap}</div></div>`;
    return { html, dim: 0.72 * P(g, 122.9, 0.6) };
  }

  /* ---------- cenas de app e suas janelas ---------- */
  const SCENES = [
    { id: "wa", a: 2.2, b: 44.45, html: waHTML, cam: WA_CAM, cur: WA_CUR, curVis: [6.8, 44.2],
      env: (g) => ({ op: Math.min(P(g, 2.2, 0.6), 1 - P(g, 44.0, 0.4, ease.inOut)) }) },
    { id: "home", a: 44.0, b: 49.0, html: homeHTML, cam: HOME_CAM, cur: HOME_CUR, curVis: [44.2, 48.55],
      env: (g) => ({ op: Math.min(P(g, 44.0, 0.4, ease.inOut), 1 - P(g, 48.5, 0.45, ease.inOut)) }) },
    { id: "ficha", a: 48.5, b: 133.1, html: fichaHTML, cam: FICHA_CAM, cur: FICHA_CUR, curVis: [48.6, 122.6],
      env: (g) => ({ op: P(g, 48.5, 0.4, ease.inOut) }) },
    { id: "biz", a: 133.0, b: 146.3, html: bizHTML, cam: BIZ_CAM, cur: BIZ_CUR, curVis: [133.35, 141.6],
      env: (g) => ({ op: 1 - P(g, 145.5, 0.7, ease.in), rad: lerp(18, 30, P(g, 142, 1.3, ease.inOut)) }) },
  ];
  window.CLICKS = SCENES.flatMap((s) => s.cur.filter((k) => k[3]).map((k) => +Tof(k[0]).toFixed(3))).concat(PHONE_TAPS.map((k) => +Tof(k[0]).toFixed(3))).sort((a, b) => a - b);
  window.WHOOSH = [2.4, 44.05, 48.3, 122.95, 132.45, 142.1, 145.6].map((g) => +Tof(g).toFixed(3));

  /* ---------- legendas (opcional) ---------- */
  function captions(t) {
    if (!D.captions) return "";
    const c = (D.cues || []).find((q) => t >= q.a && t < q.b);
    if (!c) return "";
    return `<div style="position:absolute;left:0;right:0;bottom:70px;text-align:center"><span style="display:inline-block;max-width:1300px;padding:12px 22px;border-radius:12px;background:rgba(14,14,14,.72);color:#fff;font:500 30px/1.35 var(--sans)">${esc(c.text)}</span></div>`;
  }

  /* ---------- seek ---------- */
  async function seek(t) {
    const g = G(t);
    paint($("title"), titleHTML(g));
    for (const sc of SCENES) {
      const L = layer(sc.id);
      const on = g >= sc.a && g < sc.b;
      if (!on) { L.el.style.display = "none"; continue; }
      L.el.style.display = "block";
      const e = sc.env(g);
      L.el.style.opacity = e.op;
      if (e.rad) L.win.style.borderRadius = e.rad + "px";
      paint(L.scr, sc.html(g));
      L.world.style.transform = camT(cam(sc.cam, g));
      drawCursor(L, sc.cur, g, Win(g, sc.curVis[0], sc.curVis[1], 0.3));
    }
    const ph = phoneLayer(g);
    paint($("phone"), ph.html);
    $("dim").style.opacity = ph.dim;
    paint($("mosaic"), mosaicHTML(g));
    paint($("wipe"), wipeHTML(g));
    paint($("end"), endHTML(g));
    paint($("hud"), hud(g) + captions(t));
    const imgs = [...frame.querySelectorAll("img")].filter((i) => !i.complete);
    if (imgs.length) await Promise.all(imgs.map((i) => i.decode().catch(() => {})));
  }

  // pré-carrega imagens
  const pre = ["mariana", "ana", "pedro", "luiza", "bruno", "carla", "ricardo", "sandra", "beatriz"].map((n) => BASE + `assets/demo/av-${n}.jpg`).concat([BASE + "brand/logo/cauly-logo-mark.png"]);
  await Promise.all(pre.map((src) => { const i = new Image(); i.src = src; return i.decode().catch(() => {}); }));

  window.__G = G; window.__T = Tof; window.__NS = NS; window.__RS = RS;
  // ajuda para medir posições de botões (só para desenvolvimento)
  window.__measure = (id, text) => {
    const L = layers[id]; if (!L) return null;
    const box = L.scr.getBoundingClientRect(), k = box.width / 1600;
    const els = [...L.scr.querySelectorAll("*")].filter((e) => e.children.length === 0 ? e.textContent.trim() === text : [...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim() === text));
    return els.map((e) => { const r = e.getBoundingClientRect(); return [Math.round((r.left + r.width / 2 - box.left) / k), Math.round((r.top + r.height / 2 - box.top) / k), Math.round(r.width / k), Math.round(r.height / k)]; });
  };

  Cauly.stage({ width: SW, height: SH, duration: TOTAL, fps: 30, seek, timeline: { chapters: RS }, posterAt: Tof(24) });
})();
