"""PDF do guia das 4 dores, versão 4 (pedido do Diego em 17/11 20h49: mais gráficos, telas mais fiéis, ícones
melhores e mais interatividade).

- Gráficos só com números que têm fonte: risco de falta com lembrete (p. 2), curva de quem volta (p. 4),
  o que fica da consulta (p. 6), lembrança com a pergunta de checagem (p. 7), prazo do novo código (p. 8),
  horas da semana (p. 9).
- WhatsApp no padrão do app: barra de status, ilha, cabeçalho com vídeo e ligação, papel de parede, balões com
  ponta, áudio, "digitando" e barra de mensagem com emoji, clipe, câmera e microfone.
- Interativo no PDF: índice e cabeçalhos clicáveis, botão "Abrir no WhatsApp" em cada mensagem (wa.me com o texto),
  exemplos preenchidos (sem campos para preencher, pedido do Diego 17/11 21h36), links para a versão web e a lista de espera.

Uso: python3 gerar_pdf.py [--nome Carla] -> guia.html; node render.js tmp.pdf; python3 campos.py tmp.pdf guia-4-dores.pdf
"""
import re, sys, html as H
from pathlib import Path
from urllib.parse import quote

AQUI = Path(__file__).parent
ICONES = AQUI.parent / "icones"
NOME = sys.argv[sys.argv.index("--nome") + 1] if "--nome" in sys.argv else ""
ASSINA = NOME or "[seu nome]"
FORM = "https://docs.google.com/forms/d/1_MSA_NZD6dfOQrz9hs2GQ_FftaNhvjCLPTIQJ36oo1s/viewform"
GUIA = "https://claude.ai/artifact/HM1Ms2w2NhDNk4Bnx8nsm3"
e = H.escape


def ic(nome, cls="ic", sw=None):
    s = (ICONES / f"{nome}.svg").read_text()
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S).strip()
    s = re.sub(r'class="[^"]*"', f'class="{cls}"', s, count=1)
    s = re.sub(r'\s(width|height)="24"', "", s)
    if sw:
        s = s.replace('stroke-width="2"', f'stroke-width="{sw}"')
    return re.sub(r"\s+", " ", s)


def tile():
    """Papel de parede do WhatsApp: ícones de comida em traço fino, bem claros."""
    nomes = ["apple", "coffee", "heart", "salad", "carrot", "utensils", "sun", "moon"]
    pos = [(4, 4, -12), (40, 10, 10), (20, 34, 0), (56, 40, -8), (6, 62, 14), (38, 66, -4), (62, 4, 6), (24, 4, 20)]
    g = ""
    for n, (x, y, r) in zip(nomes, pos):
        inner = re.sub(r"^.*?>|</svg>$", "", ic(n), count=1, flags=re.S)
        inner = re.sub(r"</svg>\s*$", "", inner)
        g += f'<g transform="translate({x} {y}) rotate({r} 6 6) scale(.5)">{inner}</g>'
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="80" height="80" viewBox="0 0 80 80" fill="none" stroke="#000" stroke-opacity=".07" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{g}</svg>'
    return "data:image/svg+xml;utf8," + quote(svg)


SIG = '<svg viewBox="0 0 18 12" class="sbic"><rect x="0" y="8" width="3" height="4" rx=".8"/><rect x="5" y="5.5" width="3" height="6.5" rx=".8"/><rect x="10" y="3" width="3" height="9" rx=".8"/><rect x="15" y="0" width="3" height="12" rx=".8"/></svg>'
BAT = '<svg viewBox="0 0 27 13" class="sbic"><rect x=".6" y=".6" width="22.8" height="11.8" rx="3.4" fill="none" stroke="currentColor" stroke-opacity=".4" stroke-width="1.1"/><rect x="2.4" y="2.4" width="17" height="8.2" rx="2"/><path d="M25 4.4v4.2c.9-.3 1.5-1.1 1.5-2.1s-.6-1.8-1.5-2.1z" opacity=".45"/></svg>'
WIFI = '<svg viewBox="0 0 16 12" class="sbic"><path d="M8 11.6 5.6 9.1a3.4 3.4 0 0 1 4.8 0zM3.5 7a6.4 6.4 0 0 1 9 0l-1.4 1.4a4.4 4.4 0 0 0-6.2 0zM1 4.5a10 10 0 0 1 14 0l-1.4 1.4a8 8 0 0 0-11.2 0z"/></svg>'
TICK = '<svg class="tk" viewBox="0 0 16 11" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M1 6l3 3 6-7M6 8l1 1 7-8"/></svg>'

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
:root { --ink:#000000; --ink-2:#20231E; --muted:#697064; --line:#E2E5DE; --border:#D8D5CC; --moss:#606A57; --soft:#DDE3D7; --mist:#F4F5F1;
  --pill:#EDF0E8; --grey:#D8D5CC; --night:#0E0E0E;
  --wa-bg:#F4F5F1; --wa-out:#DDE3D7; --wa-time:#697064; --wa-tick:#606A57; --wa-green:#606A57; --wa-ico:#697064; }
html, body { background:#FFFFFF; color:var(--ink); font-family:var(--sans); -webkit-print-color-adjust:exact; print-color-adjust:exact; }
a { color:inherit; text-decoration:none; }
.page { width:210mm; height:297mm; position:relative; overflow:hidden; page-break-after:always; padding:15mm 17mm 18mm; background:#FFFFFF; }
.page:last-child { page-break-after:auto; }
.ic { width:1em; height:1em; flex:none; }
.top { display:flex; justify-content:space-between; align-items:center; }
.lockup { display:inline-flex; align-items:center; gap:.22em; font-family:var(--serif); font-size:15pt; letter-spacing:-.01em; line-height:1; color:var(--ink); }
.lockup img { width:.82em; height:.82em; object-fit:contain; display:block; }
.kick { font-size:7.4pt; font-weight:700; letter-spacing:1.5pt; text-transform:uppercase; color:var(--moss); display:inline-flex; align-items:center; gap:1.6mm; }
.kick .ic { font-size:9pt; }
.navi { display:flex; gap:1.2mm; }
.navi a { width:5.4mm; height:5.4mm; border-radius:50%; display:grid; place-items:center; font-size:6.4pt; font-weight:700; color:var(--muted); border:.25mm solid var(--line); }
.navi a.on { background:var(--moss); border-color:var(--moss); color:#FFFFFF; }
h1, h2, h3 { font-family:var(--serif); font-weight:400; letter-spacing:-.01em; }
h2 { font-size:29pt; line-height:1.03; margin-top:6mm; }
h2 em, h1 em { font-style:normal; color:var(--moss); }
h3 { font-size:13.4pt; line-height:1.2; display:flex; align-items:center; gap:2.4mm; }
h3 .ic { font-size:11pt; color:var(--moss); }
.lead { font-size:10.2pt; line-height:1.5; color:var(--ink-2); margin-top:3mm; max-width:156mm; }
.small { font-size:7.6pt; color:var(--muted); line-height:1.45; }
.foot { position:absolute; left:17mm; right:17mm; bottom:9mm; display:flex; justify-content:space-between; align-items:center; font-size:7pt; color:var(--muted); }
.foot a { display:inline-flex; align-items:center; gap:1.2mm; }
.fonte { position:absolute; left:17mm; right:17mm; bottom:14mm; font-size:6.3pt; color:var(--muted); line-height:1.4; }
.two { display:grid; grid-template-columns:1fr 78mm; gap:8mm; margin-top:7mm; align-items:start; }

/* cartão de dado + gráfico */
.dado { display:grid; grid-template-columns:44mm 1fr; gap:6mm; align-items:center; margin-top:6mm; border:.25mm solid var(--line); border-radius:4mm; padding:5mm 6mm; background:linear-gradient(180deg,#FFFFFF, var(--mist)); }
.dado .big { font-family:var(--serif); font-size:40pt; line-height:.95; color:var(--moss); }
.dado .big small { display:block; font-family:var(--sans); font-size:8pt; line-height:1.4; color:var(--ink-2); margin-top:2mm; }
.dado .src { font-size:6.6pt; color:var(--muted); margin-top:2mm; line-height:1.35; }
.hb { display:grid; gap:3mm; }
.hb .r { display:grid; grid-template-columns:30mm 1fr; gap:3mm; align-items:center; font-size:8pt; color:var(--ink-2); }
.hb .bar { height:7mm; border-radius:1.6mm; background:var(--pill); position:relative; overflow:hidden; }
.hb .bar i { position:absolute; left:0; top:0; bottom:0; border-radius:1.6mm; background:var(--grey); display:flex; align-items:center; justify-content:flex-end; padding-right:2mm; font-style:normal; font-size:8pt; font-weight:700; color:var(--ink); }
.hb .bar i.m { background:var(--moss); color:#FFFFFF; }
.hb .ax { display:grid; grid-template-columns:30mm 1fr; gap:3mm; font-size:6.4pt; color:var(--muted); }
.hb .ax div { display:flex; justify-content:space-between; }

/* gráficos: frase principal à esquerda, número em destaque igual ao do gráfico */
.chart { margin-top:6mm; border:.25mm solid var(--line); border-radius:4mm; padding:5mm 6mm; background:#FFFFFF; display:grid; gap:7mm; align-items:center; }
.chart.c2 { grid-template-columns:58mm 1fr; }
.chart.c1 { grid-template-columns:1fr; gap:2mm; }
.chart.c1 .ct { display:grid; grid-template-columns:1fr 74mm; gap:8mm; align-items:end; }
.chart.c1 .ct p { margin-top:0; }
.chart .ct h4 { font-family:var(--serif); font-weight:400; font-size:17pt; line-height:1.12; }
.chart .ct h4 em { font-style:normal; color:var(--moss); }
.chart .ct p { font-size:8.2pt; line-height:1.42; color:var(--ink-2); margin-top:2.4mm; }
.chart .ct .src { display:block; font-size:6.6pt; color:var(--muted); margin-top:2.4mm; line-height:1.35; }
.cs { display:block; width:100%; height:auto; overflow:visible; }
.cs .lb { font-family:"Plus Jakarta Sans"; font-size:10.5px; fill:#20231E; }
.cs .vl { font-family:"DM Serif Display"; font-size:17px; fill:#20231E; }
.cs .vl.m { fill:#606A57; }
.cs .dl { font-family:"Plus Jakarta Sans"; font-size:11px; font-weight:700; fill:#606A57; }
.cs .ax { font-family:"Plus Jakarta Sans"; font-size:9.5px; fill:#697064; }

.dica2 { margin-top:6mm; border-left:1mm solid var(--moss); background:var(--mist); border-radius:0 3mm 3mm 0; padding:3.6mm 4.4mm; }
.dica2 small { display:flex; align-items:center; gap:1.4mm; font-size:7pt; font-weight:700; letter-spacing:1.2pt; text-transform:uppercase; color:var(--moss); }
.dica2 p { font-size:8.8pt; line-height:1.48; color:var(--ink-2); margin-top:1.6mm; }

.porque { margin-top:6mm; display:grid; grid-template-columns:58mm 1fr; gap:8mm; border-top:.35mm solid var(--ink); padding-top:5mm; }
.porque .pk b { font-family:var(--serif); font-weight:400; font-size:36pt; line-height:1; color:var(--moss); }
.porque .pk p { font-size:8.6pt; line-height:1.45; color:var(--ink-2); margin-top:2mm; }
.porque h4 { font-family:var(--serif); font-weight:400; font-size:14pt; margin-bottom:2.6mm; }
.porque .pr > div { display:grid; grid-template-columns:9mm 1fr; gap:3mm; align-items:center; margin-top:2mm; }
.porque .pr p { font-size:8.8pt; line-height:1.42; color:var(--ink-2); }

.dh4 { font-family:var(--serif); font-weight:400; font-size:14pt; line-height:1.18; }
.dh4 em { font-style:normal; color:var(--moss); }

/* passos com ícone */
.passos { display:grid; gap:4.2mm; }
.passo { display:grid; grid-template-columns:9mm 1fr; gap:3mm; }
.bolha { width:9mm; height:9mm; border-radius:2.6mm; background:var(--soft); color:var(--moss); display:grid; place-items:center; position:relative; }
.bolha .ic { font-size:12pt; }
.bolha u { position:absolute; top:-1.4mm; right:-1.4mm; width:4.2mm; height:4.2mm; border-radius:50%; background:var(--moss); color:#FFFFFF; font-size:6pt; font-weight:700; display:grid; place-items:center; text-decoration:none; }
.passo b { display:block; font-size:9.8pt; }
.passo p { font-size:8.7pt; line-height:1.45; color:var(--ink-2); margin-top:.6mm; }

/* WhatsApp no padrão do app */
.phone { border-radius:12mm; padding:2.2mm; background:linear-gradient(145deg,#2B2D29,#0F100E 60%,#25271F); box-shadow:0 0 0 .35mm #4A4D45 inset, 0 4mm 9mm rgba(14,14,14,.18); }
.screen { border-radius:10mm; overflow:hidden; background:var(--wa-bg); color:#20231E; font-family:"Helvetica Neue", Arial, sans-serif; display:flex; flex-direction:column; }
.sb { display:flex; justify-content:space-between; align-items:center; padding:2.6mm 5.6mm .8mm; font-size:7.8pt; font-weight:600; background:#FFFFFF; position:relative; }
.sb .isl { position:absolute; left:50%; top:1.6mm; width:19mm; height:5.4mm; margin-left:-9.5mm; border-radius:3mm; background:#000; }
.sb .sbi { display:flex; gap:1.2mm; align-items:center; }
.sbic { height:2.5mm; width:auto; fill:#20231E; }
.wh { display:flex; align-items:center; gap:1.8mm; padding:1.6mm 2.6mm 2.2mm; background:#FFFFFF; border-bottom:.2mm solid #E2E5DE; }
.wh > .ic { font-size:12pt; color:#20231E; margin-right:-1.4mm; }
.wh em { font-style:normal; font-size:7.4pt; color:#20231E; min-width:3mm; }
.wh img { width:8.2mm; height:8.2mm; border-radius:50%; object-fit:cover; }
.wh .who { flex:1; min-width:0; }
.wh b { display:block; font-size:8.8pt; font-weight:600; white-space:nowrap; }
.wh small { display:block; font-size:6.8pt; color:var(--wa-time); }
.wh small.typ { color:var(--wa-green); }
.wh .acts { display:flex; gap:3.4mm; color:#20231E; }
.wh .acts .ic { font-size:10pt; }
.chat { padding:2.6mm 3mm 2.6mm; display:flex; flex-direction:column; gap:1.3mm; background-color:var(--wa-bg); background-image:url("@@TILE@@"); background-size:22mm 22mm; }
.dt { align-self:center; background:#FFFFFF; color:var(--wa-time); font-size:6.6pt; padding:.8mm 2.4mm; border-radius:1.8mm; box-shadow:0 .2mm .1mm rgba(11,20,26,.1); margin:.6mm 0; }
.b { position:relative; max-width:84%; padding:1.4mm 2mm .9mm 2.2mm; border-radius:2mm; font-size:7.9pt; line-height:1.36; box-shadow:0 .2mm .1mm rgba(11,20,26,.13); white-space:pre-wrap; }
.b.in { align-self:flex-start; background:#FFFFFF; }
.b.out { align-self:flex-end; background:var(--wa-out); }
.b.in.p { border-top-left-radius:0; } .b.out.p { border-top-right-radius:0; }
.b.in.p::before { content:""; position:absolute; top:0; left:-1.6mm; border-top:2mm solid #FFFFFF; border-left:1.8mm solid transparent; }
.b.out.p::before { content:""; position:absolute; top:0; right:-1.6mm; border-top:2mm solid var(--wa-out); border-right:1.8mm solid transparent; }
.b .t { float:right; margin:1.4mm 0 -.4mm 2.4mm; font-size:6.2pt; color:var(--wa-time); display:inline-flex; align-items:center; gap:.6mm; }
.tk { width:3.6mm; height:2.4mm; color:var(--wa-tick); }
.b.img { padding:.7mm; } .b.img img { display:block; width:44mm; border-radius:1.5mm; }
.b.img .t { position:absolute; right:2mm; bottom:1.6mm; margin:0; color:#FFFFFF; text-shadow:0 0 1mm rgba(0,0,0,.5); }
.b.aud { display:grid; grid-template-columns:7.4mm 1fr; gap:1.6mm; align-items:center; width:58mm; padding:1.6mm 2mm 1.2mm; }
.b.aud img { width:7.4mm; height:7.4mm; border-radius:50%; object-fit:cover; }
.b.aud .pl { display:flex; align-items:center; gap:1.2mm; color:var(--wa-ico); }
.b.aud .pl .ic { font-size:9pt; fill:var(--wa-ico); }
.b.aud svg.wave { flex:1; height:5mm; }
.b.aud .meta { grid-column:2; display:flex; justify-content:space-between; font-size:6.2pt; color:var(--wa-time); margin-top:-.6mm; }
.b.typ { display:flex; gap:.9mm; padding:2.2mm 2.8mm; }
.b.typ i { width:1.5mm; height:1.5mm; border-radius:50%; background:#697064; }
.b.typ i:nth-child(2) { opacity:.7; } .b.typ i:nth-child(3) { opacity:.45; }
.auto { align-self:flex-end; font-size:6.2pt; color:var(--wa-time); display:flex; align-items:center; gap:.8mm; }
.ib { display:flex; align-items:center; gap:1.6mm; padding:1.8mm 2.2mm 3.4mm; background:#F4F5F1; }
.ib .fld { flex:1; display:flex; align-items:center; gap:2mm; background:#FFFFFF; border-radius:5mm; padding:1.8mm 2.8mm; font-size:7.8pt; color:var(--wa-time); }
.ib .fld .ic { font-size:9.6pt; color:var(--wa-ico); }
.ib .fld u { flex:1; text-decoration:none; }
.ib > i { width:8.4mm; height:8.4mm; border-radius:50%; background:var(--wa-green); display:grid; place-items:center; color:#FFFFFF; }
.ib > i .ic { font-size:10pt; }

/* navegador e formulário */
.browser { border-radius:3.4mm; overflow:hidden; border:.25mm solid var(--line); margin-top:6mm; box-shadow:0 3mm 8mm rgba(14,14,14,.06); }
.chrome { display:flex; align-items:center; gap:2.4mm; padding:2.4mm 3mm; background:var(--mist); border-bottom:.25mm solid var(--line); }
.dots { display:flex; gap:1.4mm; } .dots i { width:2.4mm; height:2.4mm; border-radius:50%; background:#D8D5CC; }
.url { flex:1; display:flex; align-items:center; gap:1.6mm; background:#FFFFFF; border:.25mm solid var(--line); border-radius:5mm; padding:1.2mm 3mm; font-size:7.6pt; color:var(--muted); }
.form { padding:4.4mm 5mm 5mm; display:grid; grid-template-columns:1fr 1fr; gap:2.8mm; }
.form .ft { grid-column:1 / -1; border:.25mm solid var(--line); border-top:1.4mm solid var(--moss); border-radius:2.4mm; padding:3.2mm 4mm; display:grid; grid-template-columns:1fr 40mm; gap:4mm; align-items:center; }
.form .ft b { font-size:12pt; display:block; }
.form .ft span { font-size:8pt; color:var(--muted); }
.prog { font-size:6.8pt; color:var(--muted); }
.prog div { height:1.6mm; border-radius:1mm; background:var(--pill); margin-top:1mm; overflow:hidden; }
.prog div i { display:block; height:100%; width:66%; background:var(--moss); border-radius:1mm; }
.q { border:.25mm solid var(--line); border-radius:2.4mm; padding:2.8mm 3.2mm; font-size:8.2pt; }
.q label { display:flex; gap:1.4mm; align-items:baseline; font-weight:600; margin-bottom:2mm; }
.q label u { text-decoration:none; color:var(--moss); }
.q .line { border-bottom:.25mm solid var(--grey); padding-bottom:1mm; color:var(--ink-2); font-size:7.9pt; }
.q .chips { display:flex; flex-wrap:wrap; gap:1.2mm; }
.q .chips span { border:.25mm solid var(--line); border-radius:3mm; padding:.8mm 2.2mm; font-size:7pt; color:var(--ink-2); }
.q .chips span.on { background:var(--soft); border-color:var(--moss); color:var(--moss); font-weight:600; }
.q .file { display:flex; align-items:center; gap:2mm; background:var(--mist); border-radius:1.8mm; padding:1.6mm 2.2mm; font-size:7.4pt; }
.q .file .ic { font-size:10pt; color:var(--moss); }
.q .file small { margin-left:auto; color:var(--muted); font-size:6.6pt; }
.slider { position:relative; height:6mm; margin-top:1mm; }
.slider::before { content:""; position:absolute; left:0; right:0; top:2.4mm; height:1.2mm; border-radius:1mm; background:linear-gradient(90deg,var(--moss) 0 60%, var(--pill) 60% 100%); }
.slider i { position:absolute; left:60%; top:.9mm; width:4.2mm; height:4.2mm; margin-left:-2.1mm; border-radius:50%; background:#FFFFFF; border:.6mm solid var(--moss); }
.slider span { position:absolute; top:4.6mm; font-size:6pt; color:var(--muted); }
.q .area { border:.25mm solid var(--line); border-radius:1.6mm; padding:1.6mm 2mm; color:var(--ink-2); font-size:7.9pt; min-height:9mm; }
.enviar { grid-column:1 / -1; justify-self:end; display:inline-flex; align-items:center; gap:1.6mm; background:var(--moss); color:#FFFFFF; border-radius:5mm; padding:1.8mm 4mm; font-size:8pt; font-weight:700; }

/* campos preenchíveis */
.campo { border:.25mm solid var(--grey); border-radius:2mm; background:#FFFFFF; position:relative; }
.campo.dash { border-style:dashed; }
.preencha { display:inline-flex; align-items:center; gap:1.4mm; font-size:6.8pt; font-weight:700; letter-spacing:.8pt; text-transform:uppercase; color:var(--moss); background:var(--pill); border-radius:3mm; padding:.8mm 2.2mm; }
.preencha .ic { font-size:8pt; }
.fichab { margin-top:4mm; border:.25mm solid var(--line); border-radius:3.4mm; overflow:hidden; }
.fichab .fh { display:grid; grid-template-columns:1fr 34mm; gap:3mm; padding:3mm 4mm; background:var(--mist); border-bottom:.25mm solid var(--line); font-size:8pt; align-items:center; }
.fichab .fh .campo { height:6.4mm; }
.fichab .fh label { display:flex; align-items:center; gap:2mm; }
.fichab .fh label .campo { flex:1; }
.fichab .fg { display:grid; grid-template-columns:repeat(5,1fr); }
.fichab .fg div { padding:3mm 3mm 3.4mm; border-right:.25mm solid var(--line); }
.fichab .fg div:last-child { border-right:0; }
.fichab .fg small { display:flex; align-items:center; gap:1.2mm; font-size:6.6pt; font-weight:700; letter-spacing:.8pt; text-transform:uppercase; color:var(--moss); }
.fichab .fg p { font-size:7.8pt; line-height:1.35; color:var(--ink-2); margin:1mm 0 2mm; min-height:8mm; }
.fichab .fg .campo { height:24mm; }

/* retenção */
.curva { margin-top:5mm; border:.25mm solid var(--line); border-radius:4mm; padding:4mm 5mm 3mm; background:linear-gradient(180deg,#FFFFFF, var(--mist)); }
.curva .hd { display:flex; justify-content:space-between; align-items:baseline; }
.curva .hd b { font-size:9pt; }
.curva .hd span { font-size:6.6pt; color:var(--muted); }
.curva svg { display:block; width:100%; height:auto; margin-top:1mm; }
.linha { position:relative; display:grid; gap:2.4mm; }
.linha::before { content:""; position:absolute; left:4.3mm; top:4mm; bottom:4mm; width:.35mm; background:var(--soft); }
.linha .m { display:grid; grid-template-columns:9mm 1fr; gap:3mm; position:relative; }
.linha .m .bolha { width:9mm; height:9mm; border-radius:50%; background:#FFFFFF; border:.35mm solid var(--soft); }
.linha .m.alerta .bolha { background:var(--moss); color:#FFFFFF; border-color:var(--moss); }
.linha small { font-size:6.8pt; font-weight:700; letter-spacing:1pt; text-transform:uppercase; color:var(--moss); }
.linha b { display:block; font-size:9.4pt; margin-top:.4mm; }
.linha p { font-size:8pt; line-height:1.42; color:var(--ink-2); margin-top:.4mm; }
.msgs { display:grid; grid-template-columns:1fr 1fr; gap:3.6mm; margin-top:6mm; }
.msg { border-radius:3.4mm; background:var(--wa-bg); background-image:url("@@TILE@@"); background-size:22mm 22mm; padding:3.2mm 3.6mm 3.4mm; display:flex; flex-direction:column; }
.msg .q2 { display:flex; align-items:center; gap:1.6mm; font-size:6.8pt; font-weight:700; letter-spacing:1pt; text-transform:uppercase; color:var(--moss); margin-bottom:2.2mm; }
.msg .q2 .bolha { width:6mm; height:6mm; border-radius:1.8mm; background:#FFFFFF; }
.msg .q2 .bolha .ic { font-size:8.6pt; }
.msg .b { max-width:96%; display:block; margin-right:1.6mm; }
.msg p { font-size:7.3pt; color:var(--ink-2); margin-top:2mm; line-height:1.38; flex:1; }
.wa-btn { margin-top:2.2mm; align-self:flex-start; display:inline-flex; align-items:center; gap:1.4mm; background:var(--wa-green); color:#FFFFFF; border-radius:4mm; padding:1.4mm 3mm; font-size:7.2pt; font-weight:700; }
.wa-btn .ic { font-size:8.4pt; }

/* atendimento */
.waf { display:grid; grid-template-columns:repeat(10, 3.2mm); gap:.7mm; }
.waf i { width:3.2mm; height:3.2mm; border-radius:.7mm; background:var(--pill); }
.waf i.er { background:repeating-linear-gradient(135deg,var(--grey) 0 .5mm, var(--pill) .5mm 1mm); }
.waf i.ok { background:var(--moss); }
.leg { display:grid; gap:1.6mm; margin-top:2.6mm; font-size:7.4pt; color:var(--ink-2); }
.leg div { display:flex; align-items:center; gap:1.6mm; }
.leg i { width:3mm; height:3mm; border-radius:.6mm; flex:none; }
.trilho { margin-top:6mm; }
.trilho .bar { display:grid; grid-template-columns:5fr 10fr 20fr 5fr; gap:1mm; }
.trilho .bar div { border-radius:2mm; padding:2.4mm 2.4mm; background:var(--soft); display:flex; align-items:center; gap:1.6mm; min-width:0; }
.trilho .bar div .ic { font-size:10pt; color:var(--moss); }
.trilho .bar div.hl { background:var(--moss); color:#FFFFFF; } .trilho .bar div.hl .ic { color:#FFFFFF; }
.trilho .bar b { display:block; font-size:8.8pt; } .trilho .bar small { font-size:7pt; opacity:.8; }
.trilho .ticks { display:grid; grid-template-columns:5fr 10fr 20fr 5fr; font-size:6.4pt; color:var(--muted); margin-top:1mm; }
.trilho .ticks span:last-child { display:flex; justify-content:space-between; }
.falas { display:grid; grid-template-columns:1fr 1fr; gap:3.6mm; margin-top:4mm; }
.fala { border:.25mm solid var(--line); border-radius:3mm; padding:3.6mm 4mm; }
.fala b { font-size:9.4pt; display:flex; align-items:center; gap:1.8mm; }
.fala b .ic { color:var(--moss); font-size:10pt; }
.fala ol { margin:2.4mm 0 0 4mm; font-size:9.2pt; line-height:1.5; display:grid; gap:1mm; }
.fala p { font-size:7.5pt; color:var(--muted); margin-top:2mm; line-height:1.4; display:flex; gap:1.4mm; }
.fala p .ic { font-size:8.6pt; color:var(--moss); margin-top:.2mm; }
.quote { border-left:1mm solid var(--moss); padding:1.6mm 0 1.6mm 4mm; font-family:var(--serif); font-size:14pt; line-height:1.25; margin-top:6mm; }
.quote small { display:block; font-family:var(--sans); font-size:7.4pt; color:var(--muted); margin-top:1.4mm; }
.nota { border:.25mm solid var(--line); border-radius:3mm; padding:4mm 4.4mm; background:#FFFFFF; }
.nota small { display:flex; align-items:center; gap:1.4mm; font-size:6.8pt; letter-spacing:1pt; text-transform:uppercase; color:var(--muted); font-weight:700; margin-bottom:2mm; }
.nota p { font-size:9.2pt; line-height:1.48; }
.nota p + p { margin-top:2mm; }
.nota .se { color:var(--moss); font-weight:700; }
.vb { display:flex; gap:6mm; align-items:flex-end; height:34mm; margin-top:4mm; padding-left:2mm; border-bottom:.3mm solid var(--ink); }
.vb div { width:16mm; display:flex; flex-direction:column; align-items:center; justify-content:flex-end; height:100%; }
.vb div i { width:100%; border-radius:1.8mm 1.8mm 0 0; background:var(--grey); }
.vb div.m i { background:var(--moss); }
.vb div b { font-family:var(--serif); font-weight:400; font-size:15pt; margin-bottom:1mm; }
.vb div.m b { color:var(--moss); }
.vbl { display:flex; gap:6mm; padding-left:2mm; font-size:7pt; color:var(--ink-2); margin-top:1.4mm; }
.vbl span { width:16mm; text-align:center; line-height:1.3; }
.seentao { display:grid; gap:2.6mm; margin-top:3mm; }
.seentao .r { display:grid; grid-template-columns:8mm 1fr 13mm 1fr; gap:2mm; align-items:center; font-size:9pt; font-weight:700; color:var(--moss); }
.seentao .campo { height:9mm; }
.fecha3 { display:grid; grid-template-columns:repeat(3,1fr); gap:3mm; margin-top:3mm; }
.fecha3 div small { min-height:7.6mm; display:flex; align-items:center; gap:1.4mm; font-size:7.6pt; color:var(--ink-2); margin-bottom:1.6mm; line-height:1.3; }
.fecha3 div small b { width:4.6mm; height:4.6mm; flex:none; border-radius:50%; background:var(--moss); color:#FFFFFF; font-size:6.4pt; display:grid; place-items:center; }
.fecha3 .campo { height:14mm; }

/* conteúdo */
.prazo { margin-top:6mm; border:.25mm solid var(--line); border-radius:4mm; padding:4.4mm 5mm 4mm; background:linear-gradient(180deg,#FFFFFF,var(--mist)); }
.prazo .hd { display:flex; justify-content:space-between; align-items:flex-end; }
.prazo .data { font-family:var(--serif); font-size:34pt; line-height:1; color:var(--moss); }
.prazo .hd span { font-size:8pt; color:var(--ink-2); text-align:right; line-height:1.4; }
.prazo svg { display:block; width:100%; height:auto; margin-top:3mm; }
.regras { display:grid; grid-template-columns:1fr 1fr; gap:3.6mm; margin-top:5mm; }
.regras > div { border:.25mm solid var(--line); border-radius:3mm; padding:3.6mm 4mm; }
.regras ul { list-style:none; margin-top:2mm; display:grid; gap:1.4mm; font-size:8.5pt; line-height:1.4; color:var(--ink-2); }
.regras li { display:flex; gap:1.6mm; } .regras li .ic { font-size:9pt; margin-top:.3mm; color:var(--muted); }
.regras .nao h3 .ic { color:var(--ink); }
.check { display:grid; gap:1.8mm; margin-top:3mm; }
.check div { display:flex; gap:3mm; align-items:center; border:.25mm solid var(--line); border-radius:2.4mm; padding:2.3mm 3.2mm; font-size:8.6pt; }
.check .box { width:4.4mm; height:4.4mm; border:.4mm solid var(--moss); border-radius:1.1mm; flex:none; background:#FFFFFF; }
.tarde { display:grid; gap:2.2mm; margin-top:3mm; }
.tarde div { display:grid; grid-template-columns:8mm 1fr; gap:2.4mm; align-items:center; font-size:8.4pt; line-height:1.4; color:var(--ink-2); }
.tarde .bolha { width:8mm; height:8mm; }
.pautas { display:grid; grid-template-columns:repeat(3,1fr); gap:2.6mm 3.6mm; margin-top:3.4mm; }
.pautas div { border:.25mm solid var(--line); border-radius:2.6mm; padding:2.4mm 3mm; font-size:8.4pt; line-height:1.35; }
.pautas small { display:flex; align-items:center; gap:1.2mm; font-size:6.4pt; font-weight:700; letter-spacing:1pt; text-transform:uppercase; color:var(--moss); margin-bottom:.8mm; }

/* agenda */
.agenda { border:.25mm solid var(--line); border-radius:3.4mm; overflow:hidden; margin-top:5mm; }
.ag-top { display:flex; justify-content:space-between; align-items:center; padding:2.6mm 4mm; border-bottom:.25mm solid var(--line); font-size:8.4pt; background:var(--mist); }
.ag-top b { font-size:10.4pt; display:flex; align-items:center; gap:1.8mm; } .ag-top b .ic { color:var(--moss); }
.ag { display:grid; grid-template-columns:9mm repeat(5,1fr); padding-top:1mm; padding-bottom:3mm; }
.ag .hrs, .ag .col { margin-top:2.4mm; }
.ag .dh { padding:1.6mm; font-size:7.2pt; font-weight:700; letter-spacing:1pt; text-transform:uppercase; color:var(--muted); text-align:center; border-bottom:.25mm solid var(--line); }
.ag .dh span { display:block; font-size:6.4pt; letter-spacing:0; text-transform:none; color:var(--moss); font-weight:600; }
.hrs { position:relative; }
.hrs span { position:absolute; right:1.4mm; font-size:6.2pt; color:var(--muted); transform:translateY(-50%); }
.col { position:relative; border-left:.25mm solid var(--line); }
.ev { position:absolute; left:.8mm; right:.8mm; border-radius:1.4mm; padding:.9mm 1.3mm; font-size:6.3pt; line-height:1.22; overflow:hidden; }
.ev b { display:block; font-size:6.7pt; }
.ev.at { background:var(--moss); color:#FFFFFF; }
.ev.pr { background:var(--soft); }
.ev.wa { background:#20231E; color:#FFFFFF; }
.ev.ge { background:#697064; color:#FFFFFF; }
.ev.co { background:var(--border); }
.ev.al { background:repeating-linear-gradient(135deg,#F4F5F1 0 1.4mm,#FFFFFF 1.4mm 2.8mm); color:var(--muted); }
.semana { display:grid; grid-template-columns:46mm 1fr; gap:7mm; align-items:center; margin-top:5mm; }
.donut { position:relative; width:46mm; height:46mm; }
.donut svg { width:100%; height:100%; }
.donut .c { position:absolute; inset:0; display:grid; place-content:center; text-align:center; }
.donut .c b { font-family:var(--serif); font-weight:400; font-size:22pt; line-height:1; }
.donut .c span { font-size:7pt; color:var(--muted); }
.lg2 { display:grid; grid-template-columns:1fr 1fr; gap:2mm 5mm; }
.lg2 div { display:grid; grid-template-columns:3.4mm 1fr auto; gap:2mm; align-items:center; font-size:8.4pt; border-bottom:.25mm solid var(--line); padding-bottom:1.4mm; }
.lg2 i { width:3.4mm; height:3.4mm; border-radius:.8mm; }
.lg2 b { font-family:var(--serif); font-weight:400; font-size:12pt; }
.monte { display:grid; grid-template-columns:repeat(4,1fr); gap:3mm; margin-top:4mm; }
.monte div { font-size:7.8pt; line-height:1.38; display:grid; grid-template-columns:5mm 1fr; gap:1.6mm; align-items:start; }
.monte b { width:5mm; height:5mm; border-radius:50%; background:var(--moss); color:#FFFFFF; font-size:6.6pt; display:grid; place-items:center; }

/* capa */
.capa { padding:0; display:flex; flex-direction:column; }
.capa .ctop { padding:15mm 18mm 0; }
.capa h1 { font-size:46pt; line-height:1.03; letter-spacing:-.02em; margin-top:22mm; max-width:172mm; }
.capa .csub { font-size:12pt; line-height:1.5; color:var(--ink-2); margin-top:6mm; max-width:120mm; }
.capa .para { margin-top:5mm; font-size:9pt; color:var(--moss); font-weight:700; }
.capa .cfoto { display:block; width:100%; flex:1; min-height:0; object-fit:cover; object-position:center 35%; margin-top:14mm; }

/* sumário: como num artigo, com as fontes da marca; números da direita todos iguais e alinhados */
.sumario h2 { margin-top:16mm; font-size:30pt; }
.slist { margin-top:6mm; }
.srow { display:grid; grid-template-columns:11mm auto 1fr 7mm; column-gap:2mm; align-items:baseline; color:var(--ink); }
.srow .sp { text-align:right; font-family:var(--sans); font-size:9.6pt; font-weight:600; color:var(--ink); }
.srow i { border-bottom:.3mm dotted var(--border); margin-bottom:.9mm; }
.srow.c { margin-top:4.2mm; padding-bottom:1mm; }
.srow.c:first-child { margin-top:0; }
.srow.c .sn, .srow.c .st { font-family:var(--serif); font-size:14pt; line-height:1.2; }
.srow.s { padding:.9mm 0; font-family:var(--sans); font-size:9.4pt; font-weight:600; line-height:1.3; }
.srow.s .sn { font-weight:500; color:var(--muted); }
.srow.s small { grid-column:2 / 4; font-weight:400; font-size:7.6pt; color:var(--muted); margin-top:.4mm; }

/* referências */
.refs h2 { margin-top:10mm; }
.rl { margin:7mm 0 0 5mm; display:grid; gap:3mm; font-size:9.2pt; line-height:1.5; color:var(--ink-2); }
.rl li { padding-left:2mm; }
.rl li::marker { font-weight:700; color:var(--ink); }

/* exemplos preenchidos (no lugar de campos para preencher) */
.ex { border:.25mm solid var(--line); border-radius:2mm; background:var(--mist); padding:2mm 2.4mm; font-size:8.2pt; line-height:1.45; color:var(--ink); min-height:12mm; }
.fichab .fg .ex { min-height:24mm; }
.fichab .fh span { font-size:8.4pt; color:var(--ink-2); } .fichab .fh b { color:var(--ink); margin-right:1.4mm; }
.fecha3 .ex { min-height:12mm; font-weight:600; }
.se3 { display:grid; grid-template-columns:repeat(3,1fr); gap:4mm; margin-top:3mm; }
.se3 div { border-top:.3mm solid var(--ink); padding-top:2.4mm; }
.se3 b { font-size:9.4pt; display:block; } .se3 p { font-size:8.6pt; line-height:1.45; color:var(--ink-2); margin-top:1mm; }
.check div .ic { font-size:11pt; color:var(--moss); flex:none; }

/* texto corrido */
.texto strong, .mais strong, .dica2 strong, .pronta strong { font-weight:700; color:var(--ink); }
.texto em, .mais em, .dica2 em { font-style:italic; color:inherit; background:none; padding:0; }
.texto p.forte { font-size:11.2pt; line-height:1.55; color:var(--ink-2); }
.pronta { margin-top:6mm; display:grid; grid-template-columns:52mm 1fr; gap:7mm; align-items:center; }
.pronta small { display:flex; align-items:center; gap:1.4mm; font-size:7pt; font-weight:700; letter-spacing:1.2pt; text-transform:uppercase; color:var(--moss); }
.pronta p { font-size:9pt; line-height:1.5; color:var(--ink-2); margin-top:1.6mm; }
.mais { margin-top:8mm; border-top:.3mm solid var(--ink); padding-top:4.4mm; max-width:176mm; }
.mais h3 { font-size:14pt; }
.mais p { font-size:10pt; line-height:1.62; color:var(--ink-2); margin-top:2.4mm; }
.texto { margin-top:4mm; max-width:164mm; }
.texto p { font-size:10pt; line-height:1.62; color:var(--ink-2); }
.texto p + p { margin-top:2.6mm; }
.passos.g2 { grid-template-columns:1fr 1fr; gap:6mm 9mm; margin-top:4.4mm; }
.passos.g2 .passo b { font-size:10.4pt; } .passos.g2 .passo p { font-size:9.2pt; line-height:1.5; }
.passos.g2 { gap:8mm 10mm; }
.linha.g2 { grid-template-columns:1fr 1fr; gap:4.6mm 9mm; margin-top:4.4mm; }
.linha.g2 b { font-size:10pt; } .linha.g2 p { font-size:8.6pt; }
.linha.g2::before { display:none; }
.tx4 { display:grid; grid-template-columns:repeat(4,1fr); gap:4mm; margin-top:4mm; }
.tx4 b { font-size:8.6pt; display:block; }
.tx4 p { font-size:8.2pt; line-height:1.45; color:var(--ink-2); margin-top:1mm; }

/* paleta: preto e branco como base, verde só no destaque */
.kick, .linha small, .fichab .fg small, .msg .q2, .pautas small, .dica2 small, .nota small, .trilho .bar small { color:var(--muted); }
.kick { color:var(--ink-2); }
.preencha { background:var(--mist); color:var(--ink); }
.bolha, .msg .q2 .bolha { background:var(--mist); color:var(--ink); }
.bolha u, .monte b, .fecha3 div small b { background:var(--moss); }
.navi a.on { background:var(--moss); border-color:var(--moss); }
.wa-btn, .enviar, .capa .cgo, .fecho .btn { background:var(--moss); color:#FFFFFF; }
h3 .ic, .fala b .ic, .fala p .ic, .trilho .bar div .ic, .q .file .ic, .ag-top b .ic, .regras li .ic { color:var(--ink); }
.trilho .bar div { background:var(--mist); }
.trilho .bar div.hl { background:var(--moss); color:#FFFFFF; } .trilho .bar div.hl .ic { color:#FFFFFF; }
.dica2, .quote { border-left-color:var(--ink); }
.linha .m .bolha { border-color:var(--line); }
.linha .m.alerta .bolha { background:var(--moss); border-color:var(--moss); color:#FFFFFF; }
.check .box { border-color:var(--ink); }
.q label u, .nota .se { color:var(--ink); }
.q .chips span.on { background:var(--moss); color:#FFFFFF; border-color:var(--moss); }
.prog div i { background:var(--ink); }
.slider::before { background:linear-gradient(90deg,var(--ink) 0 60%, var(--pill) 60% 100%); } .slider i { border-color:var(--ink); }
.form .ft { border-top-color:var(--ink); }
.prazo .data, .porque .pk b { color:var(--ink); }
.dh4 em, .chart .ct h4 em { color:var(--moss); }
.chart.c1 .ct h4 { font-size:13pt; }
/* grifo: fundo preto e letra branca nos títulos; verde só na capa */
h2 { line-height:1.16; }
.trilho .bar div.hl small { color:#FFFFFF; opacity:.75; }
.ev.at { background:var(--moss); color:#FFFFFF; } .ev.wa { background:var(--border); color:var(--ink); } .ev.pr { background:var(--soft); color:var(--ink); } .ev.co { background:var(--pill); } .ev.ge { background:#697064; color:#FFFFFF; }
.fecho h2 { line-height:1.16; }
h2 em, .capa h1 em { display:inline-block; font-style:normal; color:#FFFFFF; background:var(--moss); line-height:1; padding:.04em .16em .1em; border-radius:.14em; }

/* menos ícones: só ficam nas réplicas (WhatsApp, formulário), nos gráficos e nos botões */
.page .ic { display:none !important; }
.phone .ic, .browser .ic, .wa-btn .ic, .fecho .btn .ic, .enviar .ic, .foot .ic { display:revert !important; }
.passo { grid-template-columns:3.4mm 1fr; gap:2mm; }
.bolha { width:1.5mm; height:1.5mm; border-radius:50%; background:var(--ink); margin-top:1.7mm; }
.bolha:has(u) { width:auto; height:auto; background:none; border-radius:0; margin-top:0; }
.bolha u { position:static; width:auto; height:auto; background:none; color:var(--ink); font-family:var(--serif); font-size:12pt; font-weight:400; line-height:1; display:block; }
.passo:has(.bolha u) { grid-template-columns:5mm 1fr; }
.linha .m .bolha { width:3mm; height:3mm; margin-top:0; border-radius:50%; background:#FFFFFF; border:.35mm solid var(--ink); }
.linha .m.alerta .bolha { background:var(--moss); border-color:var(--moss); }
.msg .q2 .bolha { display:none; }
h3 { gap:0; }
.bolha:has(u) { display:block; }
.tarde div { grid-template-columns:3.4mm 1fr; align-items:start; }
.tarde .bolha { width:1.5mm; height:1.5mm; margin-top:1.4mm; }
.link2 .bolha { display:none; }
/* capa como livro */
.capa { position:relative; padding:0; display:block; background:#0E0E0E; color:#FFFFFF; overflow:hidden; }
.capa .cfoto { position:absolute; left:0; right:0; bottom:0; top:auto; width:100%; height:66%; object-fit:cover; object-position:50% 40%; margin:0; filter:contrast(1.05); }
.capa .cvela { position:absolute; inset:0; background:linear-gradient(180deg, #0E0E0E 0%, #0E0E0E 34%, rgba(14,14,14,.55) 42%, rgba(14,14,14,0) 52%, rgba(14,14,14,0) 70%, rgba(14,14,14,.8) 88%, #0E0E0E 100%); }
.capa .ctop { position:absolute; left:18mm; right:18mm; top:15mm; padding:0; display:flex; justify-content:space-between; align-items:center; }
.capa .ctop .lockup, .capa .ctop .lockup span { color:#FFFFFF; }
.capa .ctag { font-size:7.6pt; letter-spacing:.16em; text-transform:uppercase; font-weight:600; color:rgba(255,255,255,.78); }
.capa .cmeio { position:absolute; left:18mm; right:18mm; top:38mm; }
.capa h1 { color:#FFFFFF; font-size:48pt; line-height:1.04; letter-spacing:-.02em; margin:0; max-width:174mm; }
.capa .csub { font-family:var(--serif); font-size:17pt; line-height:1.3; color:rgba(255,255,255,.9); margin-top:7mm; max-width:176mm; }
.capa .para { color:#FFFFFF; opacity:.8; }
.capa .cbase { position:absolute; left:18mm; right:18mm; bottom:16mm; display:grid; grid-template-columns:repeat(3,1fr); gap:8mm; }
.capa .cbase b { display:block; font-family:var(--serif); font-weight:400; font-size:34pt; line-height:1; color:#FFFFFF; }
.capa .cbase span { display:block; margin-top:2.4mm; font-size:9.4pt; line-height:1.4; color:rgba(255,255,255,.82); max-width:46mm; }


/* fecho */
.fecho { background:var(--moss); color:#FFFFFF; display:flex; flex-direction:column; }
.fecho .lockup span { color:#FFFFFF; }
.fecho h2 { font-size:34pt; margin-top:30mm; max-width:170mm; color:#FFFFFF; }
.fecho h2 em { display:inline; background:none; padding:0; color:#FFFFFF; }
.fecho .lead { font-size:11.4pt; max-width:150mm; margin-top:6mm; color:#FFFFFF; opacity:.9; }
.fecho .pilares { display:grid; grid-template-columns:repeat(4,1fr); gap:4mm; margin-top:12mm; }
.fecho .pilares div { border-top:.35mm solid rgba(255,255,255,.5); padding-top:3mm; font-size:8.8pt; line-height:1.4; color:#FFFFFF; }
.fecho .pilares .ic { font-size:13pt; color:var(--soft); display:block; margin-bottom:2mm; }
.fecho .form2 { display:grid; grid-template-columns:46mm 1fr; gap:9mm; align-items:center; margin-top:auto; border-radius:4mm; padding:7mm; background:#FFFFFF; color:var(--ink); }
.fecho .form2 h3 { font-size:18pt; }
.fecho .qr { width:46mm; height:46mm; background:#FFFFFF; border-radius:2mm; }
.fecho .btn { display:inline-flex; align-items:center; gap:2mm; margin-top:4mm; background:var(--ink); color:#FFFFFF; font-weight:700; font-size:10pt; padding:3mm 6mm; border-radius:8mm; }
.fecho .link2 { margin:5mm 0 14mm; font-size:9pt; color:#D8D5CC; display:flex; align-items:center; gap:3mm; border:.25mm solid rgba(255,255,255,.25); border-radius:4mm; padding:4mm 5mm; }
.fecho .link2 .bolha { flex:none; }
.fecho .link2 a { color:#FFFFFF; font-weight:700; display:inline-flex; align-items:center; gap:1.2mm; }
.fecho .foot { color:#D8D5CC; }
.fecho .btn { background:var(--moss); color:#FFFFFF; }
.preencha { background:var(--soft); color:var(--ink); }
.form .ft { border-top-color:var(--moss); }
"""

L = '<div class="lockup"><img src="logo.png" alt=""><span>Cauly</span></div>'
SEC = [("Tempo", "clock", 2), ("Retenção", "repeat", 5), ("Atendimento", "stethoscope", 8), ("Conteúdo", "instagram", 11)]


def top(n, nome, icone):
    navi = "".join(f'<a href="#p{p}" class="{"on" if i + 1 == n else ""}">{i + 1}</a>' for i, (_, _, p) in enumerate(SEC))
    return f'<div class="top">{L}<div style="display:flex;gap:4mm;align-items:center"><span class="kick">{ic(icone)}0{n} · {nome}</span><span class="navi">{navi}</span></div></div>'


def foot(t, n):
    return f'<div class="foot"><a href="#p1">{ic("chevron-left")}Início</a><span>{t} · @@PG@@</span></div>'


def b(cls, txt, t, tick=True, ponta=True):
    return f'<div class="b {cls}{" p" if ponta else ""}">{e(txt)}<span class="t">{t}{TICK if cls == "out" and tick else ""}</span></div>'


def audio(foto, dur, t, quem="in"):
    rng = [3, 6, 9, 5, 11, 7, 13, 8, 5, 10, 14, 9, 6, 12, 7, 4, 9, 11, 6, 3, 7, 10, 5, 8, 4, 6]
    bars = "".join(f'<rect x="{i * 4}" y="{(16 - h) / 2}" width="2" height="{h}" rx="1" fill="{"#606A57" if i < 9 else "#D8D5CC"}"/>' for i, h in enumerate(rng))
    return f'''<div class="b {quem} p aud"><img src="{foto}" alt=""><div class="pl">{ic("play", "ic")}<svg class="wave" viewBox="0 0 104 16" preserveAspectRatio="none">{bars}</svg></div>
      <div class="meta"><span>{dur}</span><span>{t}</span></div></div>'''


def phone(foto, nome, inner, status="online", w=76):
    st = f'<small class="{"typ" if "digitando" in status else ""}">{status}</small>'
    return f'''<div class="phone" style="width:{w}mm"><div class="screen">
  <div class="sb"><span>9:41</span><i class="isl"></i><span class="sbi">{SIG}{WIFI}{BAT}</span></div>
  <div class="wh">{ic("chevron-left")}<em>12</em><img src="{foto}" alt=""><div class="who"><b>{nome}</b>{st}</div><span class="acts">{ic("video")}{ic("phone")}</span></div>
  <div class="chat">{inner}</div>
  <div class="ib"><span class="fld">{ic("smile")}<u>Mensagem</u>{ic("paperclip")}{ic("camera")}</span><i>{ic("mic")}</i></div></div></div>'''


def wa(txt):
    return "https://wa.me/?text=" + quote(txt)


def campo(nome, cls="campo", tipo="texto", dica="", style=""):
    return f'<div class="{cls}" data-campo="{nome}" data-tipo="{tipo}" data-dica="{e(dica)}" style="{style}"></div>'


P = []

# 1 capa: título com gancho e foto ------------------------------------------------------------------
para = f'<p class="para">Preparado para {e(NOME)}</p>' if NOME else ""
P.append(f'''<section class="page capa" id="p1">
  <img class="cfoto" src="capa.jpg" alt="">
  <div class="cvela"></div>
  <div class="ctop">{L.replace("logo.png", "logo-claro.png")}<span class="ctag">Guia prático para nutricionistas</span></div>
  <div class="cmeio">
    <h1><em>82 de cada 100</em> pacientes não chegam ao segundo retorno.</h1>
    <p class="csub">Como trazer a paciente de volta sem aumentar a sua jornada.</p>
    {para}
  </div>
</section>''')

# 2 sumário ------------------------------------------------------------------------------------------
SUM = [("1", "Tempo", 3, [
           ("1.1", "A consulta que cabe na hora", 3, "Um lembrete na véspera tira 1 em cada 4 faltas · Mensagem pronta para usar hoje · Quatro mudanças"),
           ("1.2", "A mensagem que confirma e adianta", 4, "Cada parte da mensagem e por que ela está ali · Se ela não responder"),
           ("1.3", "O questionário que ela recebe", 5, "Seis perguntas em três minutos · Ficha fechada em 10 minutos")]),
       ("2", "Retenção", 6, [
           ("2.1", "Os momentos em que ela some", 6, "A curva de quem volta · Seis momentos para chegar antes"),
           ("2.2", "A primeira semana depois da consulta", 7, "O resumo do dia 1 e o check-in do dia 7 · Se ela não responde"),
           ("2.3", "Seis mensagens para copiar", 8, "Uma mensagem por momento, com botão para o WhatsApp · Por que funcionam")]),
       ("3", "Atendimento", 9, [
           ("3.1", "Perguntas que fazem ela se sentir lembrada", 9, "O que fica de uma consulta · Um retorno de 40 minutos em quatro tempos"),
           ("3.2", "O que perguntar em cada tempo", 10, "Abrir, revisar, ajustar e fechar · Como anotar sem tirar o olho dela"),
           ("3.3", "Antes de encerrar", 11, "A pergunta de checagem · Plano “se… então” · Fechamento em três linhas")]),
       ("4", "Conteúdo", 12, [
           ("4.1", "O que muda no Instagram em 2027", 12, "O novo Código de Ética · O que não postar e o que pede cuidado · O que fazer até janeiro"),
           ("4.2", "Conteúdo que sai do consultório", 13, "Checklist antes de publicar · Uma tarde por semana · Seis pautas · De pergunta a post")]),
       ("5", "Sua semana", 14, [
           ("5.1", "As quatro dores numa semana só", 14, "Agenda de segunda a sexta · Para onde vão as 45 horas")]),
       ("", "Referências", 15, []),
       ("", "Lista de espera", 16, [])]
linhas = "".join(
    f'<a class="srow c" href="#p{pg}"><span class="sn">{n}</span><span class="st">{t}</span><i></i><span class="sp">{pg}</span></a>'
    + "".join(f'<a class="srow s" href="#p{pg2}"><span class="sn">{n2}</span><span class="st">{t2}</span><i></i><span class="sp">{pg2}</span><small>{d2}</small></a>' for n2, t2, pg2, d2 in sub)
    for n, t, pg, sub in SUM)

# 2 tempo -----------------------------------------------------------------------------------------
confirma = f"Oi, Mariana, tudo bem? Aqui é {ASSINA}. Confirmando sua consulta de quarta às 15h. Para a gente aproveitar melhor o tempo, me responde este questionário rápido até terça: seu-formulario.com/pre-consulta. Se precisar trocar, tenho quinta às 10h ou sexta às 14h."
CONF_TPL = f"Oi, [nome], tudo bem? Aqui é {ASSINA}. Confirmando sua consulta de [dia] às [hora]. Para a gente aproveitar melhor o tempo, me responde este questionário rápido até [dia]: [link do questionário]. Se precisar trocar, tenho [opção 1] ou [opção 2]."
auto = "Oi, obrigada pela mensagem. Eu respondo todas às 13h e às 17h30. Se for algo urgente sobre o seu plano, escreva URGENTE no começo."
tp = phone("perfil-1.jpg", "Mariana Alves",
    '<div class="dt">Segunda</div>' + b("out", confirma, "10:05") +
    b("in", "Oi! Confirmado sim. Já respondi o questionário", "10:12") +
    '<div class="dt">Hoje</div>' + b("in", "Bom dia, posso trocar a banana do lanche por outra fruta?", "08:47") +
    b("out", auto, "08:47") + f'<div class="auto">{ic("clock")}resposta automática</div>', w=74)
passos = [("calendar-check", "Dois dias antes: confirmação com questionário", "Ela responde em três minutos o que mudou, e você chega sabendo por onde começar."),
          ("repeat", "Duas opções de troca na mesma mensagem", "Quem não pode vir remarca na hora, em vez de sumir no dia."),
          ("file-text", "Plano a partir de modelo", "Guarde os três planos que você mais monta: quem come fora, quem acorda cedo, quem trabalha em turno. Mude só o que a consulta pediu."),
          ("message-circle", "WhatsApp em duas janelas", "Resposta automática avisando que você responde às 13h e às 17h30.")]
ps = "".join(f'<div class="passo"><span class="bolha">{ic(i)}<u>{n + 1}</u></span><div><b>{t}</b><p>{d}</p></div></div>' for n, (i, t, d) in enumerate(passos))
P.append(f'''<section class="page" id="p2">{top(1, "Tempo", "clock")}
  <h2>A consulta que <em>cabe</em> na hora</h2>
  <div class="texto">
    <p class="forte">Uma mensagem no WhatsApp na véspera tira <strong>1 em cada 4 faltas</strong>. Leva cinco minutos para escrever, serve para todas as pacientes e, com um questionário de seis perguntas junto, faz ela chegar à consulta com metade da conversa pronta.</p>
  </div>
  <div class="chart c2"><div class="ct"><h4>Com o lembrete, o risco de faltar cai <em>24%</em>.</h4><p>Risco de faltar à consulta, em índice: sem lembrete = 100.</p><span class="src">475 mil consultas em Buenos Aires. Preprint medRxiv, 2026, dado preliminar.</span></div>
    <svg viewBox="0 0 400 128" class="cs">
      <text x="0" y="22" class="lb">Sem lembrete</text><rect x="0" y="30" width="330" height="26" rx="5" fill="#D8D5CC"/><text x="338" y="48" class="vl">100</text>
      <text x="0" y="82" class="lb">Lembrete por WhatsApp na véspera</text><rect x="0" y="90" width="250.8" height="26" rx="5" fill="#606A57"/><text x="258.8" y="108" class="vl m">76</text>
      <line x1="250.8" x2="250.8" y1="30" y2="116" stroke="#606A57" stroke-dasharray="2 2"/>
      <rect x="252" y="30" width="78" height="26" fill="#606A57" opacity=".14"/><text x="291" y="47" text-anchor="middle" class="dl">−24%</text>
    </svg></div>
  <div class="texto" style="margin-top:5mm"><p>E ela resolve a queixa mais comum de quem atende. <em>“Demoro muito nas consultas”</em> é o comentário mais curtido no vídeo de passo a passo de consulta mais visto do YouTube, com 51 mil visualizações. Quando o que mudou chega antes, você ouve menos, <strong>digita menos</strong> e usa o tempo para ajustar o plano.</p></div>
  <div class="pronta"><div><small>{ic("send-horizontal")}Pronta para usar hoje</small><p>Troque o que está entre colchetes e mande dois dias antes de cada consulta. O botão abre o WhatsApp com o texto pronto.</p></div>
    <div class="msg">{b("out", CONF_TPL, "10:05")}<a class="wa-btn" href="{wa(CONF_TPL)}">{ic("send-horizontal")}Abrir no WhatsApp</a></div></div>
  <h3 style="margin-top:9mm">{ic("list-checks")}Quatro mudanças que devolvem tempo</h3>
  <div class="passos g2">{ps}</div>
  {foot("Tempo", 2)}
</section>''')

PARTES = [("calendar-check", "Dois dias antes", "Dá tempo de ela responder o questionário e de você ler antes de chamar. Na véspera, o lembrete curto já resolve."),
          ("user-round-check", "Nome dela e o seu", "A mensagem abre como conversa, não como aviso de sistema. Ela responde mais quando sabe que é você."),
          ("file-text", "O link do questionário", "Seis perguntas, três minutos. É o que faz ela chegar com a conversa começada."),
          ("repeat", "Duas opções de troca", "Quem não pode vir remarca ali mesmo. Sem as opções, ela tende a não responder e faltar."),
          ("clock", "Resposta automática", "Fora das duas janelas do dia, ela sabe quando você responde, e você não para a consulta para olhar o celular.")]
partes = "".join(f'<div class="passo"><span class="bolha">{ic(i)}</span><div><b>{t}</b><p>{d}</p></div></div>' for i, t, d in PARTES)
P.append(f'''<section class="page" id="p2b">{top(1, "Tempo", "clock")}
  <h2>A mensagem que <em>confirma</em> e adianta</h2>
  <div class="texto">
    <p>Esta é a mensagem que faz o <strong>trabalho mais pesado</strong> do capítulo. Ela confirma a consulta, traz o questionário e já oferece outro horário, tudo de uma vez. Abaixo, cada parte e o motivo de ela estar ali.</p>
  </div>
  <div class="two" style="grid-template-columns:1fr 74mm;margin-top:6mm">
    <div><div class="passos">{partes}</div>
      <div class="dica2"><small>{ic("lightbulb")}Comece por aqui</small><p>Se for mudar uma coisa só nesta semana, <strong>mude a confirmação</strong>. Ela leva cinco minutos para montar e serve para todas as pacientes. Os planos a partir de modelo e as duas janelas de WhatsApp você encaixa aos poucos.</p></div></div>
    <div>{tp}</div>
  </div>
  <div class="mais"><h3>Se ela não responder</h3><p>Sem resposta até a véspera, mande só o <strong>lembrete curto</strong>, com o dia e o horário. Muita gente lê e esquece de responder, e o lembrete curto é o que ela vê na hora certa.</p><p>Se mesmo assim não houver confirmação, um <strong>áudio de 15 segundos</strong> no dia costuma resolver. E o questionário não se perde: nos primeiros cinco minutos da consulta, você faz as seis perguntas em voz alta.</p></div>
  {foot("Tempo", 3)}
</section>''')

# 3 tempo: formulário e ficha ---------------------------------------------------------------------
P.append(f'''<section class="page" id="p3">{top(1, "Tempo", "clock")}
  <h2>O questionário que ela <em>recebe</em></h2>
  <p class="lead">Seis perguntas, três minutos para ela. Monte no formulário que você já usa e mande o link junto com a confirmação.</p>
  <div class="browser"><div class="chrome"><div class="dots"><i></i><i></i><i></i></div><div class="url">{ic("external-link")}seu-formulario.com/pre-consulta</div></div>
    <div class="form">
      <div class="ft"><div><b>Antes da sua consulta</b><span>Leva três minutos. Assim a consulta rende mais.</span></div><div class="prog">4 de 6 respondidas<div><i></i></div></div></div>
      <div class="q"><label><u>1</u>O que mudou desde a última consulta?</label><div class="chips"><span class="on">Rotina</span><span>Peso</span><span class="on">Treino</span><span>Sono</span><span>Nada</span></div><div class="line" style="margin-top:1.6mm">Comecei a treinar de manhã e o almoço mudou de horário</div></div>
      <div class="q"><label><u>2</u>O que foi mais fácil de seguir?</label><div class="line">O café da manhã</div></div>
      <div class="q"><label><u>3</u>O que não coube na sua rotina?</label><div class="line">O lanche da tarde no trabalho</div></div>
      <div class="q"><label><u>4</u>Fez algum exame novo? Pode anexar a foto.</label><div class="file">{ic("file-text")}exame-outubro.jpg<small>1,2 MB</small></div></div>
      <div class="q"><label><u>5</u>De 0 a 10, como está o seu sono?</label><div class="slider"><i></i><span style="left:0">0</span><span style="left:57%">6</span><span style="right:0">10</span></div></div>
      <div class="q"><label><u>6</u>O que você quer resolver nesta consulta?</label><div class="area">Parar de chegar morrendo de fome no jantar</div></div>
      <span class="enviar">Enviar respostas{ic("send-horizontal")}</span>
    </div>
  </div>
  <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:9mm"><h3>{ic("notebook-pen")}Ficha fechada em 10 minutos</h3><span class="preencha">Exemplo</span></div>
  <p class="lead" style="margin-top:1.6mm">Cinco campos, escritos logo depois da consulta e antes de chamar a próxima paciente. O <strong>campo 1</strong> é o mais importante: é dele que sai a primeira pergunta do próximo retorno.</p>
  <div class="fichab">
    <div class="fh"><span><b>Paciente</b> Mariana Alves · 2º retorno</span><span><b>Data</b> 12/11</span></div>
    <div class="fg">
      <div><small>{ic("message-circle")}1</small><p>O que ela contou, com as palavras dela</p><div class="ex">“Chego morrendo de fome no jantar e acabo beliscando enquanto cozinho.”</div></div>
      <div><small>{ic("scale")}2</small><p>O que mudou: peso, exame, sintoma</p><div class="ex">Peso estável. Começou a treinar de manhã, e o almoço mudou para as 13h30.</div></div>
      <div><small>{ic("heart")}3</small><p>O que vocês combinaram</p><div class="ex">Lanche da tarde pronto na bolsa. Jantar até as 20h.</div></div>
      <div><small>{ic("calendar-check")}4</small><p>O que checar no próximo retorno</p><div class="ex">Se o lanche coube no trabalho. Fome no jantar, de 0 a 10.</div></div>
      <div><small>{ic("clock")}5</small><p>O que ficou pendente com você</p><div class="ex">Mandar a lista de lanches que aguentam fora da geladeira.</div></div>
    </div>
  </div>
  {foot("Tempo", 3)}
</section>''')

# 4 retenção: curva + linha do tempo + celular ----------------------------------------------------
pts = [(70, 100.0, "1ª consulta"), (330, 67.4, "1º retorno"), (590, 17.7, "2º retorno")]
Y = lambda v: 32 + (100 - v) * 1.2
p0, p1, p2 = [(x, Y(v)) for x, v, _ in pts]
linha = f"M{p0[0]},{p0[1]} C{p0[0] + 110},{p0[1]} {p1[0] - 110},{p1[1]} {p1[0]},{p1[1]} C{p1[0] + 110},{p1[1]} {p2[0] - 120},{p2[1]} {p2[0]},{p2[1]}"
area = linha + f" L{p2[0]},152 L{p0[0]},152 Z"
marc = "".join(f'<circle cx="{x}" cy="{Y(v)}" r="6" fill="#FFFFFF" stroke="#606A57" stroke-width="3"/>'
               f'<text x="{x}" y="{Y(v) - 13}" text-anchor="middle" font-family="DM Serif Display" font-size="24" fill="{"#606A57" if v < 50 else "#0E0E0E"}">{str(v).replace(".", ",").replace(",0", "")}%</text>'
               f'<text x="{x}" y="172" text-anchor="middle" font-family="Plus Jakarta Sans" font-size="13" fill="#697064">{lb}</text>' for x, v, lb in pts)
grade = f'<line x1="40" x2="640" y1="{Y(0)}" y2="{Y(0)}" stroke="#D8D5CC" stroke-width="1"/>'
curva = f'''<svg viewBox="0 0 660 182"><defs><linearGradient id="ga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#606A57" stop-opacity=".28"/><stop offset="1" stop-color="#606A57" stop-opacity="0"/></linearGradient></defs>
  <rect x="{p1[0]}" y="22" width="{p2[0] - p1[0]}" height="130" fill="#DDE3D7" opacity=".5"/>
  {grade}<path d="{area}" fill="url(#ga)"/><path d="{linha}" fill="none" stroke="#606A57" stroke-width="3.5" stroke-linecap="round"/>
  {marc}</svg>'''
rp = phone("perfil-2.jpg", "Camila Martins",
    '<div class="dt">Dia 1</div>' +
    b("out", "Camila, o resumo do que combinamos:\n1) café da manhã com proteína\n2) lanche da tarde pronto na bolsa\n3) jantar até as 20h\nSe algo não couber na semana, me conta que a gente ajusta.", "18:30") +
    '<div class="dt">Dia 7</div>' +
    b("out", "Oi, Camila. Uma semana de plano: o que está sendo mais fácil e o que está pesando?", "10:02") +
    b("in", "O café da manhã está ótimo. O lanche da tarde eu ainda esqueço", "10:20") +
    audio("perfil-2.jpg", "0:41", "10:21"), w=70)
MOM = [("calendar-check", "Dia 0", "Retorno marcado antes de sair", "A adesão subiu quando a nutri passou a marcar o próximo encontro na consulta.", False),
       ("file-text", "Dia 1", "Resumo do combinado", "Por escrito, para ela consultar durante a semana.", False),
       ("message-circle", "Dia 7", "Check-in da semana", "Uma pergunta aberta rende mais que “tudo certo?”.", False),
       ("bell-ring", "Dia 13", "Véspera, com o compromisso dela", "Citar o compromisso baixou as faltas de 21,1% para 14,2%.", False),
       ("triangle-alert", "Dia 30", "Quando ela começa a sumir", "Parou de mandar foto, remarcou duas vezes, só responde “tudo certo”.", True),
       ("calendar-x", "Dia 45", "Retorno vencido", "Duas opções concretas, sem culpa.", True)]
mom = "".join(f'<div class="m{" alerta" if a else ""}"><span class="bolha">{ic(i)}</span><div><small>{d}</small><b>{t}</b><p>{p}</p></div></div>' for i, d, t, p, a in MOM)
P.append(f'''<section class="page" id="p4">{top(2, "Retenção", "repeat")}
  <h2>Os momentos em que ela <em>some</em></h2>
  <div class="texto">
    <p>Quase nenhuma paciente <strong>avisa que vai parar</strong>. Ela deixa de mandar foto, remarca uma vez, depois outra, e um dia não marca o próximo retorno. Quando você percebe, já faz um mês.</p>
    <p>Num ambulatório universitário com 872 pacientes, 82 de cada 100 não chegaram ao segundo retorno. <em>É um estudo só, não a média do país</em>, mas o desenho da curva é o que quase todo consultório reconhece: a maior queda vem entre o <strong>primeiro e o segundo retorno</strong>.</p>
  </div>
  <div class="chart c1"><div class="ct" style="display:block"><h4>De cada 100 pacientes, <em>82</em> não chegam ao segundo retorno.</h4></div>{curva}</div>
  <div class="texto" style="margin-top:4mm"><p>A boa notícia é que <strong>esses momentos têm data</strong>. Dá para saber quando ela costuma sumir e chegar antes, com uma mensagem curta e pessoal. Os dois primeiros acontecem ainda no consultório e no dia seguinte; os dois últimos, quando o sumiço já começou.</p></div>
  <h3 style="margin-top:6mm">{ic("calendar-days")}Seis momentos para chegar antes</h3>
  <div class="linha g2">{mom}</div>
  <div class="dica2" style="margin-top:5mm"><small>{ic("lightbulb")}Na prática</small><p>Quando marcar o retorno, já anote na agenda as datas do dia 1, do dia 7 e da véspera. Assim as mensagens saem no dia certo, sem depender de você lembrar no meio da semana.</p></div>
  {foot("Retenção", 4)}
</section>''')

RP = [("file-text", "Dia 1: o resumo por escrito", "Até 80% do que é dito na consulta pode ser esquecido. O resumo vira a referência dela durante a semana, e você não precisa repetir tudo no retorno."),
      ("list-checks", "Três metas, não dez", "Numeradas e com as palavras que ela usou. Ela lembra melhor de três coisas concretas do que de um plano inteiro."),
      ("message-circle", "Dia 7: uma pergunta aberta", "“Tudo certo?” recebe “tudo”. Perguntar o que está fácil e o que está pesando traz a resposta que você precisa para ajustar."),
      ("heart", "Quando ela responde", "Responda primeiro ao que ela mandou: a foto, o áudio, a dificuldade. A orientação vem depois. É isso que faz ela continuar mandando.")]
rpt = "".join(f'<div class="passo"><span class="bolha">{ic(i)}</span><div><b>{t}</b><p>{d}</p></div></div>' for i, t, d in RP)
P.append(f'''<section class="page" id="p4b">{top(2, "Retenção", "repeat")}
  <h2>A primeira semana <em>depois</em> da consulta</h2>
  <div class="texto">
    <p>Os dias logo depois da consulta <strong>decidem se ela volta</strong>. É quando o plano encontra a rotina de verdade e as primeiras dificuldades aparecem. Duas mensagens fazem diferença aqui: o resumo no dia seguinte e uma pergunta no sétimo dia.</p>
    <p>Mensagens entre as consultas ajudaram as pacientes a perder, em média, <strong>2,28 kg a mais</strong> em 12 ensaios clínicos. O que conta não é a frequência, é <em>a mensagem ser dela</em> e não de um modelo genérico.</p>
  </div>
  <div class="two" style="grid-template-columns:1fr 74mm;margin-top:6mm">
    <div class="passos">{rpt}</div>
    <div>{rp}</div>
  </div>
  <div class="mais"><h3>Se ela não responde ao check-in</h3><p>Uma semana sem resposta ainda <strong>não é sumiço</strong>. Espere mais três ou quatro dias e mande uma mensagem que cite algo pessoal: a viagem, o filho, o trabalho novo. É a mensagem “Quando ela começa a sumir”, na próxima página.</p></div>
  {foot("Retenção", 5)}
</section>''')

# 5 retenção: mensagens para copiar ---------------------------------------------------------------
sig = f"\n{ASSINA}"
MS = [
  ("calendar-check", "Antes de ela sair", "Combinado então: nosso próximo encontro é dia 2, às 15h. É nele que a gente ajusta o que não coube na sua rotina.", "Fale na consulta e mande por escrito logo depois."),
  ("file-text", "Dia seguinte", "[Nome], o resumo do que combinamos: 1) [meta 1] 2) [meta 2] 3) [meta 3]. Se algo não couber na semana, me conta que a gente ajusta antes do retorno." + sig, "Até 80% do que é dito na consulta pode ser esquecido."),
  ("message-circle", "Dia 7", "Oi, [nome]. Uma semana de plano: o que está sendo mais fácil e o que está pesando?", "Se ela mandar foto, responda a foto antes de qualquer outra coisa."),
  ("bell-ring", "Véspera do retorno", "Oi, [nome]. Amanhã às [hora] é o nosso retorno. Você se comprometeu a [meta dela]; traz como foi para a gente olhar junto.", "Use a meta com as palavras que ela usou."),
  ("heart", "Quando ela começa a sumir", "Oi, [nome], lembrei de você porque falamos de [algo que ela contou]. Como estão as coisas? Se a rotina apertou, a gente simplifica o plano para essa fase." + sig, "Cite algo pessoal: a viagem, o filho, o trabalho novo."),
  ("calendar-x", "Retorno vencido", "Oi, [nome]. Seu retorno ficou para trás, e tudo bem. Tenho [opção 1] ou [opção 2] esta semana. Qual fica melhor para você?", "Duas opções são mais fáceis de responder que “quando você pode?”."),
]
cards = "".join(f'''<div class="msg"><div class="q2"><span class="bolha">{ic(i)}</span>{q}</div>{b("out", m, "10:0" + str(n + 1))}<p>{d}</p>
  <a class="wa-btn" href="{wa(m)}">{ic("send-horizontal")}Abrir no WhatsApp</a></div>''' for n, (i, q, m, d) in enumerate(MS))
P.append(f'''<section class="page" id="p5">{top(2, "Retenção", "repeat")}
  <h2>Seis mensagens para <em>copiar</em></h2>
  <p class="lead">Uma para cada um dos seis momentos deste capítulo. Toque em “Abrir no WhatsApp”: a mensagem abre pronta, você escolhe a paciente e troca o que está entre colchetes.</p>
  <div class="msgs">{cards}</div>
  <div class="porque">
    <div class="pk"><b>+2,28 kg</b><p>de perda de peso a mais quando a paciente recebeu mensagens entre as consultas, na média de 12 ensaios clínicos.</p></div>
    <div class="pr"><h4>Por que essas seis funcionam</h4>
      <div><span class="bolha">{ic("message-circle")}</span><p><b>Curtas.</b> Cabem na tela sem rolar, e ela responde no mesmo minuto.</p></div>
      <div><span class="bolha">{ic("heart")}</span><p><b>Pessoais.</b> Usam o nome e uma frase dela. Ela percebe que você lembrou.</p></div>
      <div><span class="bolha">{ic("calendar-check")}</span><p><b>Com data.</b> Dizem qual é o próximo passo e quando ele acontece.</p></div></div>
  </div>
  {foot("Retenção", 5)}
</section>''')

# 6 atendimento ----------------------------------------------------------------------------------
def _q(k):
    x, y = (k % 10) * 12, (k // 10) * 12
    if k < 10:
        return f'<rect x="{x}" y="{y}" width="10" height="10" rx="2" fill="#606A57"/>'
    if k < 20:
        return f'<rect x="{x}" y="{y}" width="10" height="10" rx="2" fill="#FFFFFF" stroke="#606A57" stroke-width="1.2"/><path d="M{x + 2.5} {y + 7.5}l5-5" stroke="#606A57" stroke-width="1.2"/>'
    return f'<rect x="{x}" y="{y}" width="10" height="10" rx="2" fill="#E2E5DE"/>'
waf = f'''<svg viewBox="0 0 320 118" class="cs">{"".join(_q(k) for k in range(100))}
  <g transform="translate(136 6)"><rect width="10" height="10" rx="2" fill="#606A57"/><text x="16" y="9" class="vl" style="font-size:15px">10</text><text x="40" y="9" class="lb">lembra certo</text></g>
  <g transform="translate(136 30)"><rect width="10" height="10" rx="2" fill="#FFFFFF" stroke="#606A57" stroke-width="1.2"/><path d="M2.5 7.5l5-5" stroke="#606A57" stroke-width="1.2"/><text x="16" y="9" class="vl" style="font-size:15px">10</text><text x="40" y="9" class="lb">lembra errado</text></g>
  <g transform="translate(136 54)"><rect width="10" height="10" rx="2" fill="#E2E5DE"/><text x="16" y="9" class="vl" style="font-size:15px">80</text><text x="40" y="9" class="lb">esquece logo depois</text></g>
  <text x="136" y="104" class="ax">cada quadrado: 1 de cada 100 coisas</text><text x="136" y="116" class="ax">ditas na consulta</text></svg>'''
T = [("message-circle", "Abrir", "5 min", ["Da última vez você me contou que [frase dela]. Como ficou isso?", "O que mudou desde o nosso último encontro?"], "Leia a ficha dela cinco minutos antes de chamar."),
     ("clipboard-check", "Revisar", "10 min", ["De 0 a 10, quanto o plano coube na sua semana?", "O que foi mais fácil? O que pesou?", "Exame novo: o que é, o que mudou, o que fazer."], "Ponha o exame novo ao lado do anterior antes da consulta."),
     ("pen-line", "Ajustar", "20 min", ["Se a gente mudasse uma coisa só hoje, qual seria?", "O que pode dar errado nessa semana? E se acontecer, o que você faz?"], "Anote só as frases dela, com as palavras dela."),
     ("circle-check-big", "Fechar", "5 min", ["O que muda a partir de amanhã: uma coisa só.", "O que observar até o retorno.", "A data do próximo encontro, já marcada."], "Termine com a pergunta de checagem.")]
trilho = "".join(f'<div class="{"hl" if n == 2 else ""}">{ic(i)}<span><b>{t}</b><small>{m}</small></span></div>' for n, (i, t, m, _, _) in enumerate(T))
falas = "".join(f'<div class="fala"><b>{ic(i)}{t} · {m}</b><ol>{"".join(f"<li>{e(x)}</li>" for x in l)}</ol><p>{ic("lightbulb")}<span>{d}</span></p></div>' for i, t, m, l, d in T)
TX = [("Abrir · 5 min", "Comece pelo que ela contou da última vez, com as palavras dela. É o momento em que ela percebe que você lembrou."),
      ("Revisar · 10 min", "O que funcionou e o que pesou na semana, e o exame novo ao lado do anterior."),
      ("Ajustar · 20 min", "A maior parte da consulta. Uma mudança de cada vez, pensando no que pode dar errado."),
      ("Fechar · 5 min", "Uma coisa só para amanhã, o que observar e a data do próximo encontro já marcada.")]
txt = "".join(f'<div><b>{t}</b><p>{d}</p></div>' for t, d in TX)
P.append(f'''<section class="page" id="p6">{top(3, "Atendimento", "stethoscope")}
  <h2>Perguntas que fazem ela se sentir <em>lembrada</em></h2>
  <div class="texto">
    <p>A paciente não volta só pelo plano. Ela volta quando sente que <strong>você lembra dela</strong>: da viagem que ia fazer, do lanche que não cabia no trabalho, <em>da frase que ela disse na última consulta</em>.</p>
    <p>O problema é que a memória dela também falha. Boa parte do que é dito numa consulta se perde logo depois, e parte do que fica é lembrado errado. Por isso a consulta precisa de perguntas que façam ela <strong>falar</strong>, e não só ouvir.</p>
  </div>
  <div class="chart c2"><div class="ct"><h4>Só <em>1 em cada 10</em> coisas ditas na consulta ela lembra do jeito certo.</h4><p>Até 80% do que é dito pode ser esquecido logo depois, e quase metade do que fica é lembrado errado.</p><span class="src">Kessels, 2003, citado pela AHRQ, agência de qualidade em saúde dos EUA.</span></div>
    {waf}</div>
  <h3 style="margin-top:7mm">{ic("clock")}Um retorno de 40 minutos</h3>
  <div class="trilho" style="margin-top:3mm"><div class="bar">{trilho}</div><div class="ticks"><span>0</span><span>5 min</span><span>15 min</span><span><span>35 min</span><span>40</span></span></div></div>
  <div class="tx4">{txt}</div>
  <div class="mais"><h3>Por que essa divisão</h3><p>O tempo maior fica no Ajustar porque é ali que a consulta muda a semana dela. Abrir e Revisar existem para que esses 20 minutos comecem do ponto certo, e Fechar garante que ela saia com uma coisa só para fazer amanhã.</p></div>
  {foot("Atendimento", 6)}
</section>''')

P.append(f'''<section class="page" id="p6b">{top(3, "Atendimento", "stethoscope")}
  <h2>O que perguntar em <em>cada tempo</em></h2>
  <div class="texto">
    <p>As perguntas abaixo saíram dos roteiros de consulta mais vistos e comentados no YouTube e das recomendações de comunicação em saúde. Não precisa usar todas. Escolha uma ou duas por tempo e repita até virarem suas.</p>
    <p>Repare que quase todas são <strong>abertas</strong> e usam o que ela disse antes. É isso que transforma a consulta numa conversa, e a conversa é o que ela lembra quando chega em casa.</p>
  </div>
  <div class="falas">{falas}</div>
  <div class="quote">“Esqueça o computador. Foque 100% da sua atenção no paciente enquanto ele fala.”<small>Annie Bello, no vídeo de atendimento nutricional com 65 mil views.</small></div>
  <div class="mais"><h3>Como anotar sem tirar o olho dela</h3><p>Durante a consulta, anote só as frases dela, entre aspas, e as palavras que ela usou para as metas. O resto você completa na ficha de cinco campos, nos dez minutos depois que ela sai (página 4).</p><p>No próximo retorno, a primeira pergunta sai dessas aspas. “Da última vez você me disse que o lanche da tarde não cabia no trabalho. Como ficou isso?” Ela não lembra que disse. <strong>Você lembrou.</strong></p></div>
  {foot("Atendimento", 7)}
</section>''')

# 7 atendimento: checagem e se/então --------------------------------------------------------------
SE = [("Uma situação concreta", "“Se eu chegar depois das 19h” funciona. “Se eu tiver fome” é vago demais para ela reconhecer na hora."),
      ("Uma ação só, que ela já sabe fazer", "“Como o lanche que deixei pronto.” Nada que dependa de comprar, cozinhar ou decidir no momento."),
      ("Com as palavras dela", "Ela escreve, ou dita e você anota do jeito que ela falou. Plano escrito pela nutri vira regra; escrito por ela vira combinado.")]
se = "".join(f'<div><b>{t}</b><p>{d}</p></div>' for t, d in SE)
f3 = "".join(f'<div><small><b>{k}</b>{t}</small><div class="ex">{x}</div></div>' for k, t, x in [(1, "O que muda a partir de amanhã: uma coisa só", "Levar o lanche da tarde pronto na bolsa."), (2, "O que ela vai observar até o retorno", "A fome na hora do jantar, de 0 a 10."), (3, "A data do próximo encontro, já marcada", "Quarta, 3 de dezembro, às 15h.")])
P.append(f'''<section class="page" id="p7">{top(3, "Atendimento", "stethoscope")}
  <h2>Antes de <em>encerrar</em></h2>
  <div class="texto">
    <p>Os últimos cinco minutos decidem <strong>o que ela leva para casa</strong>. Duas ferramentas ajudam: a pergunta de checagem, em que ela explica o plano com as palavras dela, e o plano “se… então”, que prepara a resposta para o momento em que a rotina sair do roteiro.</p>
  </div>
  <div class="two" style="grid-template-columns:1fr 1fr;gap:9mm">
    <div>
      <h3>{ic("message-circle")}A pergunta de checagem</h3>
      <div class="msg" style="margin-top:3.4mm">{b("out", "Para eu ter certeza de que expliquei bem: como você vai fazer no almoço do trabalho a partir de amanhã?", "15:38")}</div>
      <svg viewBox="0 0 290 150" class="cs" style="margin-top:4mm">
        <line x1="0" x2="250" y1="120" y2="120" stroke="#20231E" stroke-width="1"/>
        <line x1="0" x2="250" y1="{120 - 82}" y2="{120 - 82}" stroke="#E2E5DE" stroke-dasharray="3 3"/><line x1="0" x2="250" y1="{120 - 69}" y2="{120 - 69}" stroke="#E2E5DE" stroke-dasharray="3 3"/>
        <rect x="20" y="{120 - 69}" width="62" height="69" rx="4" fill="#D8D5CC"/><text x="51" y="{120 - 69 - 7}" text-anchor="middle" class="vl" style="font-size:20px">69%</text>
        <rect x="112" y="{120 - 82}" width="62" height="82" rx="4" fill="#606A57"/><text x="143" y="{120 - 82 - 7}" text-anchor="middle" class="vl m" style="font-size:20px">82%</text>
        <path d="M196 {120 - 69}v-13" stroke="#606A57" stroke-width="1.4" marker-end="url(#ar)"/><defs><marker id="ar" viewBox="0 0 8 8" refX="4" refY="4" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L8 4L0 8z" fill="#606A57"/></marker></defs>
        <text x="204" y="{120 - 72}" class="dl">+13</text><text x="204" y="{120 - 60}" class="ax">pontos</text>
        <text x="51" y="136" text-anchor="middle" class="lb">sem a pergunta</text><text x="143" y="136" text-anchor="middle" class="lb">com a pergunta</text></svg>
      <p class="small" style="margin-top:1mm"><b style="color:var(--ink)">Pedir para ela repetir com as palavras dela sobe a lembrança do plano de 69% para 82%.</b> Estudo EM-TeBa, 2020.</p>
    </div>
    <div>
      <h3>{ic("repeat")}Plano “se… então”</h3>
      <div class="nota" style="margin-top:3.4mm"><small>{ic("notebook-pen")}Resumo da consulta · Mariana</small>
        <p><span class="se">Se</span> eu chegar com fome depois das 19h, <span class="se">então</span> como o lanche que deixei pronto antes de sair.</p>
        <p><span class="se">Se</span> esquecer a marmita, <span class="se">então</span> peço prato feito com arroz, feijão, proteína e salada.</p>
        <p><span class="se">Se</span> tiver almoço de família no domingo, <span class="se">então</span> começo pelo prato de salada.</p>
      </div>
      <p class="small" style="margin-top:2.4mm">Planos simples e específicos funcionam melhor que planos complexos, numa análise de 70 intervenções.</p>
    </div>
  </div>
  <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:9mm"><h3>{ic("pen-line")}Como escrever um bom “se… então”</h3></div>
  <div class="se3">{se}</div>
  <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:8mm"><h3>{ic("circle-check-big")}Fechamento em três linhas</h3><span class="preencha">Exemplo</span></div>
  <div class="fecha3">{f3}</div>
  <div class="dica2"><small>{ic("lightbulb")}Leve para a ficha</small><p>Copie as três linhas do fechamento para a ficha dela. No próximo retorno, a primeira pergunta é sobre a linha 1, com as palavras que ela usou. É isso que faz ela se sentir lembrada.</p></div>
  {foot("Atendimento", 7)}
</section>''')

# 8 conteúdo -------------------------------------------------------------------------------------
meses = [("nov", 0), ("dez", 1), ("jan", 2), ("fev", 3)]
x0, x1 = 20, 640
X = lambda m: x0 + (x1 - x0) * m / 3
xv = X(2 + 22 / 31)
mt = "".join(f'<line x1="{X(m)}" x2="{X(m)}" y1="30" y2="44" stroke="#D8D5CC"/><text x="{X(m) + 4}" y="58" font-family="Plus Jakarta Sans" font-size="11" fill="#697064">{n} {"2026" if m < 2 else "2027"}</text>' for n, m in meses)
prazo = f'''<svg viewBox="0 0 660 66"><rect x="{x0}" y="32" width="{x1 - x0}" height="10" rx="5" fill="#EDF0E8"/>
  <rect x="{x0}" y="32" width="{xv - x0}" height="10" rx="5" fill="#606A57" opacity=".85"/>{mt}
  <circle cx="{xv}" cy="37" r="9" fill="#FFFFFF" stroke="#606A57" stroke-width="3"/><text x="{xv}" y="20" text-anchor="middle" font-family="Plus Jakarta Sans" font-size="11" font-weight="700" fill="#606A57">entra em vigor</text></svg>'''
chk = "".join(f'<div>{ic("circle-check-big")}{t}</div>' for k, t in enumerate(["O post ensina algo que ela pode usar hoje", "Não aparece paciente nem dado dela", "Não promete resultado", "Marca ou parceria está declarada", "Se usou IA, isso está claro"], 1))
P.append(f'''<section class="page" id="p8">{top(4, "Conteúdo", "instagram")}
  <h2>O que muda no Instagram em <em>2027</em></h2>
  <div class="texto">
    <p>O novo Código de Ética e de Conduta dos nutricionistas (Resolução CFN 856/2026) passa a valer em <strong>23 de janeiro de 2027</strong>, depois do adiamento previsto na Resolução CFN 858/2026. A partir daí, <em>o seu perfil conta como consultório para as regras</em>.</p>
    <p>Para quem já publica com cuidado, <strong>pouca coisa muda</strong>. Saem o antes e depois, a promessa de resultado e o dado de paciente sem autorização. Entra mais transparência: parceria declarada em todo post e aviso quando o conteúdo foi feito com IA.</p>
    <p>Dá tempo de revisar o perfil com calma, e o melhor conteúdo para isso continua vindo do próprio consultório.</p>
  </div>
  <div class="prazo"><div class="hd"><div class="data">23 jan 2027</div><span>o perfil passa a valer<br>como consultório para as regras</span></div>{prazo}</div>
  <div class="regras">
    <div class="nao"><h3>{ic("circle-x")}Não poste</h3><ul><li>{ic("circle-x")}Antes e depois de paciente</li><li>{ic("circle-x")}Promessa de resultado, como “perca 5 kg em 30 dias”</li><li>{ic("circle-x")}Imagem ou dados de quem você atende sem autorização</li></ul></div>
    <div><h3>{ic("triangle-alert")}Pede mais cuidado</h3><ul><li>{ic("triangle-alert")}Parceria ou marca declarada em todo post</li><li>{ic("triangle-alert")}Conteúdo feito com IA: o novo código tem uma seção sobre isso</li><li>{ic("triangle-alert")}O perfil vale como consultório para as regras</li></ul></div>
  </div>
  <div class="mais" style="margin-top:7mm"><h3>O que fazer até janeiro</h3><p>Comece pelos posts fixados e pelos destaques, que são o que alguém vê primeiro no perfil. Tire antes e depois e depoimentos com resultado em número. Nos posts com marca, deixe a parceria clara na legenda, não só na marcação.</p><p>Se alguma paciente aparece no perfil, guarde a autorização por escrito. E, se você usa IA para escrever ou criar imagens, diga isso no post. Uma tarde basta para revisar tudo.</p></div>
  <div class="dica2" style="margin-top:6mm"><small>{ic("lightbulb")}Na dúvida</small><p>Antes de publicar, leia o post como se você fosse a paciente que aparece nele, ou alguém do conselho. Se precisar explicar o post, <strong>reescreva</strong>. A checklist da próxima página resolve isso em um minuto.</p></div>
  {foot("Conteúdo", 8)}
</section>''')

P.append(f'''<section class="page" id="p8b">{top(4, "Conteúdo", "instagram")}
  <h2>Conteúdo que sai do <em>consultório</em></h2>
  <div class="texto">
    <p>As melhores pautas já estão na sua agenda: são as <strong>perguntas que as pacientes repetem</strong> toda semana. Se três pessoas perguntaram a mesma coisa, muita gente que ainda não te segue tem a mesma dúvida.</p>
    <p>Gravar uma tarde por semana, em sequência, custa menos do que gravar um pouco todo dia. E a checklist abaixo resolve o novo código em um minuto, antes de cada post.</p>
  </div>
  <div class="two" style="grid-template-columns:1fr 1fr;margin-top:6mm;gap:7mm">
    <div><div style="display:flex;justify-content:space-between;align-items:center"><h3>{ic("list-checks")}Antes de publicar</h3></div><div class="check">{chk}</div></div>
    <div><h3>{ic("camera")}Uma tarde por semana</h3><div class="tarde">
      <div><span class="bolha">{ic("notebook-pen")}</span>Durante a semana, anote as perguntas que as pacientes repetem.</div>
      <div><span class="bolha">{ic("camera")}</span>Numa tarde, escolha três e grave tudo em sequência. Edite e agende de uma vez.</div>
      <div><span class="bolha">{ic("sparkles")}</span>Carrossel para quem salva; Reels para chegar em quem ainda não te segue.</div></div></div>
  </div>
  <h3 style="margin-top:7mm">{ic("lightbulb")}Seis pautas tiradas do próprio consultório</h3>
  <div class="pautas">
    <div><small>{ic("file-text")}Carrossel</small>O que eu pergunto antes de montar o seu plano</div><div><small>{ic("play")}Reels</small>Por que eu peço seus exames antigos</div>
    <div><small>{ic("file-text")}Carrossel</small>O que acontece entre uma consulta e outra</div><div><small>{ic("play")}Reels</small>Como ler um rótulo em 10 segundos</div>
    <div><small>{ic("file-text")}Carrossel</small>O que fazer quando a semana sai do plano</div><div><small>{ic("play")}Reels</small>A dúvida da semana no consultório</div>
  </div>
  <div class="mais" style="margin-top:7mm"><h3>De pergunta a post</h3><p>Pegue a pergunta <strong>exatamente como a paciente fez</strong> e use como título. Responda como você responderia na consulta, em três ou quatro frases, e termine com o que a pessoa pode fazer hoje.</p><p>Uma pergunta rende um carrossel de cinco telas ou um Reels de 30 segundos. Três por semana, gravadas na mesma tarde, mantêm o perfil ativo sem tomar o seu horário de atendimento.</p></div>
  {foot("Conteúdo", 9)}
</section>''')

# 9 semana --------------------------------------------------------------------------------------
H0, PX = 8, 11.6  # mm por hora


def ev(c, h0, h1, t, s=""):
    return f'<div class="ev {c}" style="top:{(h0 - H0) * PX + .3:.1f}mm;height:{(h1 - h0) * PX - .8:.1f}mm"><b>{t}</b>{s}</div>'


DIAS = ["Seg", "Ter", "Qua", "Qui", "Sex"]
AT = [False, True, False, True, False]
cols = []
for i, a in enumerate(AT):
    x = ev("al", 12, 13.25, "Almoço") + ev("wa", 13.25, 13.75, "WhatsApp") + ev("wa", 17.5, 18, "WhatsApp")
    if a:
        x += ev("at", 8, 12, "Consultas", "4 · 50 min + ficha") + ev("at", 14, 17, "Consultas", "3 · 50 min + ficha") + ev("ge", 17, 17.5, "Fichas")
    elif i == 0:
        x += ev("ge", 8, 10, "Gestão", "agenda, cobranças") + ev("co", 10, 12, "Gravar conteúdo", "os posts da semana") + ev("co", 14, 16, "Editar conteúdo", "cortar, legendar, agendar") + ev("ge", 16, 17.5, "Comentários e directs")
    elif i == 4:
        x += ev("pr", 8, 11, "Montar os planos", "de quinta") + ev("pr", 11, 12, "Enviar os planos") + ev("ge", 14, 17.5, "Retenção e fechamento", "quem está sumindo, recibos")
    else:
        x += ev("pr", 8, 11, "Montar os planos", "de terça") + ev("pr", 11, 12, "Enviar os planos", "com um áudio curto") + ev("pr", 14, 17.5, "Planos e ajustes", "retornos da semana")
    cols.append(f'<div class="col" style="height:{10 * PX}mm;background:repeating-linear-gradient(180deg,var(--line) 0 .2mm,transparent .2mm {PX}mm)">{x}</div>')
hrs = "".join(f'<span style="top:{(h - H0) * PX}mm">{h}h</span>' for h in range(8, 19))
sub = ["gestão", "atende", "planos", "atende", "planos"]
dh = "".join(f'<div class="dh">{d}<span>{s}</span></div>' for d, s in zip(DIAS, sub))
titulo_ag = f"Agenda da semana · {e(NOME)}" if NOME else "Agenda da semana"
HR = [("Atender", 14, "#606A57"), ("Planos", 11.5, "#DDE3D7"), ("Gestão e retenção", 8, "#697064"), ("WhatsApp", 7.5, "#D8D5CC"), ("Conteúdo", 4, "#EDF0E8")]
tot = sum(h for _, h, _ in HR)
ac, arcs = 0, ""
R, C = 40, 2 * 3.14159265 * 40
for _, h, c in HR:
    dl = C * h / tot
    arcs += f'<circle cx="50" cy="50" r="{R}" fill="none" stroke="{c}" stroke-width="16" stroke-dasharray="{dl - 1.2:.2f} {C:.2f}" stroke-dashoffset="{-ac:.2f}" transform="rotate(-90 50 50)"/>'
    ac += dl
lg = "".join(f'<div><i style="background:{c}"></i><span>{n}</span><b>{str(h).replace(".", ",")}h</b></div>' for n, h, c in HR)
P.append(f'''<section class="page" id="p9">{top(4, "Sua semana", "calendar-days")}
  <h2>As quatro dores numa <em>semana só</em></h2>
  <p class="lead">Juntando os quatro capítulos, esta é uma semana possível para quem atende terça e quinta. Os planos ficam para o dia seguinte a cada atendimento, o WhatsApp tem duas janelas por dia e o conteúdo ganha uma manhã só dele.</p>
  <div class="agenda"><div class="ag-top"><b>{ic("calendar-days")}{titulo_ag}</b><span>consultas de 50 min + 10 min de ficha</span></div>
    <div class="ag"><div class="dh"></div>{dh}<div class="hrs">{hrs}</div>{"".join(cols)}</div>
  </div>
  <div class="semana">
    <div class="donut"><svg viewBox="0 0 100 100">{arcs}</svg><div class="c"><b>{str(tot).replace(".0", "")}h</b><span>na semana</span></div></div>
    <div><h4 class="dh4">Das 45 horas, <em>14 são de consulta</em>. As outras 31 fazem a consulta funcionar.</h4><div class="lg2" style="margin-top:2.6mm">{lg}</div></div>
  </div>
  <div class="monte">
    <div><b>1</b>Marque os dias em que você atende</div><div><b>2</b>No dia seguinte a cada um, um bloco para os planos</div>
    <div><b>3</b>Almoço e duas janelas fixas de WhatsApp</div><div><b>4</b>Gestão, retenção e conteúdo no que sobrar</div>
  </div>
  <div class="foot"><a href="#p1">{ic("chevron-left")}Início</a><span><a href="{GUIA}" style="color:var(--moss);font-weight:700">Monte a sua com os seus dias na versão interativa {ic("external-link")}</a> · @@PG@@</span></div>
</section>''')

# referências, como num artigo ---------------------------------------------------------------------
REFS = ["Lembretes e faltas em consultas: revisão de 61 estudos. <em>BMC Health Services Research</em>, 2023.",
        "Lembrete por WhatsApp cerca de 24 h antes da consulta: 475 mil consultas em Buenos Aires, risco relativo de faltar 0,76. Preprint <em>medRxiv</em>, 2026 (dado preliminar).",
        "Adesão às consultas de retorno em ambulatório universitário de nutrição clínica, 872 pacientes. Dialnet. Um estudo, não a média do país.",
        "Teste A/B de mensagens de lembrete, Clalit Health Services. PMC7310733.",
        "Skinner et al. Mensagens entre consultas e perda de peso, 12 ensaios clínicos. <em>Obesity Reviews</em>, 2020.",
        "Kessels, R. P. C. Patients’ memory for medical information. <em>Journal of the Royal Society of Medicine</em>, 2003. Citado pela AHRQ.",
        "AHRQ, Agency for Healthcare Research and Quality. <em>Teach-Back: Intervention</em>.",
        "EM-TeBa. Pergunta de checagem (teach-back) e lembrança das orientações. <em>International Journal of Emergency Medicine</em>, 2020.",
        "Carrero et al. Planos “se… então” para alimentação saudável, 70 intervenções, 2019.",
        "Adriaanse et al. Planos de implementação e comportamento alimentar, 2011.",
        "Conselho Federal de Nutricionistas. Resoluções CFN 856/2026 e 858/2026 (Código de Ética e de Conduta do Nutricionista). Cobertura de Exame e Metrópoles, 2026. O texto oficial em cfn.org.br é o que vale.",
        "Socialinsider. Benchmarks de engajamento do Instagram, 2026.",
        "Pesquisa Cauly nos vídeos de consulta e plano alimentar mais vistos do YouTube e nos comentários mais curtidos, incluindo os vídeos de Annie Bello, 17/11/2026."]
refs = "".join(f"<li>{r}</li>" for r in REFS)
P.append(f'''<section class="page refs" id="p15b">{L}
  <h2>Referências</h2>
  <ol class="rl">{refs}</ol>
  <div class="mais"><h3>Notas</h3><p>A grade de 100 quadrados da página 8 ilustra a proporção descrita por Kessels; não é uma medição nova. Os exemplos de conversa usam nomes fictícios. A versão on-line deste guia tem botão de copiar em cada mensagem: {GUIA}</p></div>
  {foot("Referências", 15)}
</section>''')

# 10 fecho --------------------------------------------------------------------------------------
qr = re.sub(r"<\?xml.*?\?>", "", (AQUI / "qr.svg").read_text()).replace("<svg ", '<svg style="width:100%;height:100%" ', 1)
pil = "".join(f'<div>{ic(i)}{t}</div>' for i, t in [("clock", "O que mudou chega antes da consulta"), ("repeat", "O combinado não se perde entre um retorno e outro"), ("stethoscope", "A frase dela está na tela na hora de prescrever"), ("sparkles", "Junto com o software que você já usa")])
P.append(f'''<section class="page fecho" id="p10">{L.replace("logo.png", "logo-claro.png")}
  <h2>As quatro dores têm uma coisa em comum: o contexto da paciente <em>na hora certa</em>.</h2>
  <p class="lead">A gente está desenvolvendo uma camada que deixa esse contexto pronto antes de cada consulta, junto com o software que você já usa. Um grupo pequeno de nutricionistas está testando.</p>
  <div class="pilares">{pil}</div>
  <div class="form2"><div class="qr">{qr}</div>
    <div><h3>Entre na lista de espera</h3><p class="small" style="font-size:9pt; margin-top:2mm">Leva um minuto. Aponte a câmera para o código ou toque no botão. A gente avisa quando abrir para o seu software.</p>
      <a class="btn" href="{FORM}">Entrar na lista de espera{ic("arrow-right")}</a></div></div>
  <div class="link2"><span class="bolha">{ic("mouse-pointer-click")}</span><span>Este guia também tem uma versão interativa, com botão de copiar em cada mensagem e a sua semana montada com os seus dias. <a href="{GUIA}">Abrir o guia interativo{ic("external-link")}</a></span></div>
  <div class="foot"><a href="#p1">{ic("chevron-left")}Início</a><span>cauly.co</span></div>
</section>''')

TOT = len(P)
P = [re.sub(r'id="p\d+b?"', f'id="p{i + 1}"', p.replace("@@PG@@", f"{i + 1:02d} / {TOT:02d}"), count=1) for i, p in enumerate(P)]
doc = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Quatro dores do consultório · Cauly</title>
<link rel="stylesheet" href="../../../brand/tokens.css"><style>{CSS.replace("@@TILE@@", tile())}</style></head><body>{"".join(P)}</body></html>'''
(AQUI / "guia.html").write_text(doc)
print("ok", TOT, "páginas", NOME or "(sem nome)")
