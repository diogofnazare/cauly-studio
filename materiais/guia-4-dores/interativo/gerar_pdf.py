"""PDF do guia das 4 dores (versão 3, pedido do Diego em 16/11 23h17): páginas brancas, texto preto,
verdes da marca só nos destaques, telas de WhatsApp, navegador e agenda.

Uso: python3 gerar_pdf.py [--nome Carla]  -> guia.html; depois render.js (Playwright, A4) -> guia-4-dores.pdf
O nome personaliza a capa, a assinatura das mensagens e a agenda.
"""
import re, sys, html as H
from pathlib import Path

AQUI = Path(__file__).parent
NOME = sys.argv[sys.argv.index("--nome") + 1] if "--nome" in sys.argv else ""
ASSINA = NOME or "[seu nome]"
FORM = "https://docs.google.com/forms/d/1_MSA_NZD6dfOQrz9hs2GQ_FftaNhvjCLPTIQJ36oo1s/viewform"
GUIA = "https://claude.ai/artifact/HM1Ms2w2NhDNk4Bnx8nsm3"

TICK = '<svg class="tk" viewBox="0 0 16 11" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M1 6l3 3 6-7M6 8l1 1 7-8"/></svg>'
BACK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M15 18l-6-6 6-6"/></svg>'
SEND = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 19V5M5 12l7-7 7 7"/></svg>'

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
:root { --ink:#0E0E0E; --ink-2:#20231E; --muted:#697064; --line:#E2E5DE; --moss:#606A57; --soft:#DDE3D7; --mist:#F4F5F1;
  --wa-bg:#EFEAE2; --wa-out:#D9FDD3; --wa-time:#667781; --wa-tick:#53BDEB; }
html, body { background:#FFFFFF; color:var(--ink); font-family:var(--sans); -webkit-print-color-adjust:exact; print-color-adjust:exact; }
.page { width:210mm; height:297mm; position:relative; overflow:hidden; page-break-after:always; padding:16mm 17mm 18mm; background:#FFFFFF; }
.page:last-child { page-break-after:auto; }
.top { display:flex; justify-content:space-between; align-items:center; }
.lockup { display:flex; align-items:center; gap:2mm; font-family:var(--serif); font-size:13pt; }
.lockup img { width:5.6mm; height:5.6mm; }
.kick { font-size:7.4pt; font-weight:700; letter-spacing:1.5pt; text-transform:uppercase; color:var(--moss); }
h1, h2, h3 { font-family:var(--serif); font-weight:400; letter-spacing:-.01em; }
h2 { font-size:30pt; line-height:1.03; margin-top:6mm; }
h2 em, h1 em { font-style:normal; color:var(--moss); }
h3 { font-size:14pt; line-height:1.2; }
.lead { font-size:10.4pt; line-height:1.5; color:var(--ink-2); margin-top:3mm; max-width:150mm; }
.small { font-size:7.6pt; color:var(--muted); line-height:1.45; }
.foot { position:absolute; left:17mm; right:17mm; bottom:9mm; display:flex; justify-content:space-between; font-size:7pt; color:var(--muted); }
.fonte { position:absolute; left:17mm; right:17mm; bottom:14mm; font-size:6.4pt; color:var(--muted); line-height:1.4; }
.num { display:flex; gap:5mm; align-items:baseline; border-top:.35mm solid var(--ink); padding-top:3.5mm; margin-top:6mm; }
.num b { font-family:var(--serif); font-weight:400; font-size:34pt; line-height:1; color:var(--moss); flex:none; }
.num p { font-size:9.4pt; line-height:1.45; color:var(--ink-2); }
.num small { display:block; font-size:7pt; color:var(--muted); margin-top:1mm; }
.two { display:grid; grid-template-columns:1fr 80mm; gap:9mm; margin-top:8mm; align-items:start; }
.passos { display:grid; gap:4.6mm; }
.passo { display:grid; grid-template-columns:7mm 1fr; gap:3mm; }
.passo i { font-style:normal; width:7mm; height:7mm; border-radius:50%; background:var(--soft); color:var(--moss); font-weight:700; font-size:8.4pt; display:grid; place-items:center; }
.passo b { display:block; font-size:10pt; }
.passo p { font-size:9pt; line-height:1.45; color:var(--ink-2); margin-top:.6mm; }

/* WhatsApp */
.phone { width:76mm; border-radius:11mm; padding:2.4mm; background:#1B1C1A; }
.screen { border-radius:9mm; overflow:hidden; background:var(--wa-bg); color:#111B21; font-family:"Helvetica Neue", Arial, sans-serif; display:flex; flex-direction:column; }
.sb { display:flex; justify-content:space-between; padding:3mm 6mm 1mm; font-size:8pt; font-weight:600; background:#FFFFFF; }
.wh { display:flex; align-items:center; gap:2.4mm; padding:1.4mm 3mm 2.4mm; background:#FFFFFF; border-bottom:.2mm solid #E9EDEF; }
.wh svg { width:4.4mm; height:4.4mm; color:#54656F; }
.wh img { width:8.4mm; height:8.4mm; border-radius:50%; object-fit:cover; }
.wh b { display:block; font-size:9pt; font-weight:600; }
.wh small { display:block; font-size:7pt; color:var(--wa-time); }
.chat { padding:3mm 2.4mm; display:flex; flex-direction:column; gap:1.5mm; background-color:var(--wa-bg); background-image:radial-gradient(rgba(0,0,0,.035) .25mm, transparent .3mm); background-size:3.4mm 3.4mm; }
.dt { align-self:center; background:#FFFFFF; color:var(--wa-time); font-size:6.8pt; padding:.9mm 2.4mm; border-radius:1.8mm; }
.b { max-width:86%; padding:1.5mm 2mm 1mm 2.2mm; border-radius:1.8mm; font-size:8.1pt; line-height:1.36; box-shadow:0 .2mm .1mm rgba(11,20,26,.13); white-space:pre-wrap; }
.b.in { align-self:flex-start; background:#FFFFFF; border-top-left-radius:0; }
.b.out { align-self:flex-end; background:var(--wa-out); border-top-right-radius:0; }
.b .t { float:right; margin:1.4mm 0 -.4mm 2.4mm; font-size:6.4pt; color:var(--wa-time); display:inline-flex; align-items:center; gap:.6mm; }
.tk { width:3.6mm; height:2.4mm; color:var(--wa-tick); }
.b.img { padding:.7mm; } .b.img img { display:block; width:46mm; border-radius:1.4mm; }
.b.img .t { margin:1mm 1mm 0; }
.auto { align-self:flex-end; font-size:6.4pt; color:var(--wa-time); }
.ib { display:flex; align-items:center; gap:2mm; padding:2mm 2.4mm 3.4mm; background:#F0F2F5; }
.ib span { flex:1; background:#FFFFFF; border-radius:5mm; padding:2mm 3.4mm; font-size:8pt; color:var(--wa-time); }
.ib i { width:8.6mm; height:8.6mm; border-radius:50%; background:#00A884; display:grid; place-items:center; }
.ib i svg { width:4mm; height:4mm; color:#FFFFFF; }

/* navegador e formulário */
.browser { border-radius:3mm; overflow:hidden; border:.25mm solid var(--line); margin-top:7mm; }
.chrome { display:flex; align-items:center; gap:2.4mm; padding:2.4mm 3mm; background:var(--mist); border-bottom:.25mm solid var(--line); }
.dots { display:flex; gap:1.4mm; } .dots i { width:2.4mm; height:2.4mm; border-radius:50%; background:#D3D7CF; }
.url { flex:1; background:#FFFFFF; border:.25mm solid var(--line); border-radius:5mm; padding:1.2mm 3mm; font-size:7.6pt; color:var(--muted); }
.form { padding:5mm; display:grid; grid-template-columns:1fr 1fr; gap:3mm; }
.form .ft { grid-column:1 / -1; border:.25mm solid var(--line); border-top:1.4mm solid var(--moss); border-radius:2.4mm; padding:3.4mm 4mm; }
.form .ft b { font-size:12pt; display:block; }
.form .ft span { font-size:8pt; color:var(--muted); }
.q { border:.25mm solid var(--line); border-radius:2.4mm; padding:3mm 3.4mm; font-size:8.4pt; }
.q label { display:block; font-weight:600; margin-bottom:2mm; }
.q .line { border-bottom:.25mm solid #C9CEC4; padding-bottom:1mm; color:var(--muted); font-size:8pt; }
.escala { display:flex; gap:.9mm; }
.escala span { width:5.2mm; height:5.2mm; border-radius:50%; border:.25mm solid var(--line); font-size:6.8pt; display:grid; place-items:center; }
.escala span.on { background:var(--moss); color:#FFFFFF; border-color:var(--moss); }

/* ficha */
.ficha { margin-top:7mm; display:grid; grid-template-columns:repeat(5,1fr); gap:2.4mm; }
.ficha div { border-top:.35mm solid var(--ink); padding-top:2mm; font-size:8.4pt; line-height:1.4; }
.ficha small { display:block; font-size:6.8pt; font-weight:700; letter-spacing:1pt; color:var(--moss); margin-bottom:1mm; }

/* retenção */
.mom { display:grid; gap:2.6mm; }
.mom div { display:grid; grid-template-columns:15mm 1fr; gap:3mm; border-top:.25mm solid var(--line); padding-top:2.6mm; }
.mom small { font-size:7pt; font-weight:700; letter-spacing:1pt; text-transform:uppercase; color:var(--moss); padding-top:.6mm; }
.mom b { display:block; font-size:9.8pt; }
.mom p { font-size:8.4pt; line-height:1.45; color:var(--ink-2); margin-top:.6mm; }
.msgs { display:grid; grid-template-columns:1fr 1fr; gap:4mm; margin-top:7mm; }
.msg { border-radius:3mm; background:var(--wa-bg); padding:3.4mm; }
.msg .q2 { font-size:7pt; font-weight:700; letter-spacing:1pt; text-transform:uppercase; color:var(--moss); margin-bottom:2mm; }
.msg .b { max-width:100%; display:block; }
.msg p { font-size:7.6pt; color:var(--ink-2); margin-top:2mm; line-height:1.4; }

/* atendimento */
.tempos { display:grid; grid-template-columns:5fr 10fr 20fr 5fr; gap:1.2mm; margin-top:7mm; }
.tempos div { background:var(--soft); border-radius:2mm; padding:2.6mm 2.4mm; }
.tempos div.hl { background:var(--moss); color:#FFFFFF; }
.tempos b { display:block; font-size:9.4pt; } .tempos small { font-size:7.4pt; opacity:.8; }
.falas { display:grid; grid-template-columns:1fr 1fr; gap:4mm; margin-top:4mm; }
.fala { border:.25mm solid var(--line); border-radius:3mm; padding:4mm; }
.fala b { font-size:9.6pt; }
.fala ol { margin:2mm 0 0 4mm; font-size:8.6pt; line-height:1.5; display:grid; gap:1mm; }
.fala p { font-size:7.8pt; color:var(--muted); margin-top:2mm; line-height:1.4; }
.nota { border:.25mm solid var(--line); border-radius:3mm; padding:4mm 4.4mm; }
.nota small { display:block; font-size:6.8pt; letter-spacing:1pt; text-transform:uppercase; color:var(--muted); font-weight:700; margin-bottom:2mm; }
.nota p { font-size:9.6pt; line-height:1.5; }
.nota p + p { margin-top:2mm; }
.nota .se { color:var(--moss); font-weight:600; }
.escreva { margin-top:3mm; display:grid; gap:5.2mm; }
.escreva span { display:block; border-bottom:.3mm solid #C9CEC4; height:6mm; font-size:8.6pt; color:var(--muted); }
.quote { border-left:1mm solid var(--moss); padding:2mm 0 2mm 4mm; font-family:var(--serif); font-size:15pt; line-height:1.25; margin-top:7mm; }
.quote small { display:block; font-family:var(--sans); font-size:7.6pt; color:var(--muted); margin-top:1.6mm; }

/* conteúdo */
.data { font-family:var(--serif); font-size:52pt; line-height:1; color:var(--moss); margin-top:7mm; }
.regras { display:grid; grid-template-columns:1fr 1fr; gap:4mm; margin-top:6mm; }
.regras div { border:.25mm solid var(--line); border-radius:3mm; padding:4mm; }
.regras ul { margin:2mm 0 0 4mm; font-size:8.8pt; line-height:1.5; color:var(--ink-2); }
.check { display:grid; gap:2mm; margin-top:3mm; }
.check div { display:flex; gap:3mm; align-items:center; border:.25mm solid var(--line); border-radius:2.4mm; padding:2.6mm 3.4mm; font-size:9pt; }
.check i { width:4.2mm; height:4.2mm; border:.35mm solid var(--moss); border-radius:1mm; flex:none; }
.pautas { display:grid; grid-template-columns:repeat(3,1fr); gap:3mm 4mm; margin-top:4mm; }
.pautas div { border-top:.3mm solid var(--ink); padding-top:2mm; font-size:9pt; line-height:1.35; }
.pautas small { display:block; font-size:6.6pt; font-weight:700; letter-spacing:1pt; text-transform:uppercase; color:var(--moss); margin-bottom:.6mm; }

/* agenda */
.agenda { border:.25mm solid var(--line); border-radius:3mm; overflow:hidden; margin-top:6mm; }
.ag-top { display:flex; justify-content:space-between; align-items:center; padding:3mm 4mm; border-bottom:.25mm solid var(--line); font-size:9pt; }
.ag-top b { font-size:11pt; }
.ag { display:grid; grid-template-columns:9mm repeat(5,1fr); padding-top:2mm; }
.ag .dh { padding:2mm; font-size:7.4pt; font-weight:700; letter-spacing:1pt; text-transform:uppercase; color:var(--muted); text-align:center; border-bottom:.25mm solid var(--line); }
.ag .dh span { display:block; font-size:6.6pt; letter-spacing:0; text-transform:none; color:var(--moss); font-weight:600; }
.hrs { position:relative; }
.hrs span { position:absolute; right:1.4mm; font-size:6.4pt; color:var(--muted); transform:translateY(-50%); }
.col { position:relative; height:150mm; border-left:.25mm solid var(--line); background:repeating-linear-gradient(180deg, var(--line) 0 .2mm, transparent .2mm 15mm); }
.ev { position:absolute; left:.8mm; right:.8mm; border-radius:1.4mm; padding:1mm 1.4mm; font-size:6.6pt; line-height:1.25; overflow:hidden; }
.ev b { display:block; font-size:6.9pt; }
.ev.at { background:var(--moss); color:#FFFFFF; }
.ev.pr { background:var(--soft); border-left:.8mm solid var(--moss); }
.ev.wa { background:#E7F5EC; border-left:.8mm solid #00A884; }
.ev.ge { background:var(--mist); border-left:.8mm solid #9AA192; }
.ev.co { background:#FFFFFF; border:.25mm dashed var(--moss); }
.ev.al { background:repeating-linear-gradient(135deg,#F7F8F5 0 1.4mm,#FFFFFF 1.4mm 2.8mm); color:var(--muted); }
.resumo { display:flex; gap:5mm; flex-wrap:wrap; padding:3mm 4mm; border-top:.25mm solid var(--line); font-size:8pt; }
.monte { display:grid; grid-template-columns:repeat(4,1fr); gap:3mm; margin-top:5mm; }
.monte div { font-size:8.4pt; line-height:1.4; border-top:.3mm solid var(--ink); padding-top:2mm; }
.monte b { display:block; font-family:var(--serif); font-weight:400; font-size:16pt; color:var(--moss); }

/* capa */
.capa h1 { font-size:54pt; line-height:.98; margin-top:28mm; }
.capa .lead { font-size:12pt; margin-top:7mm; max-width:140mm; }
.capa .para { margin-top:10mm; display:inline-block; padding:2.4mm 4mm; border-radius:6mm; background:var(--soft); color:var(--moss); font-size:9pt; font-weight:600; }
.capa .idx { position:absolute; left:17mm; right:17mm; bottom:34mm; display:grid; grid-template-columns:repeat(4,1fr); gap:4mm; }
.capa .idx div { border-top:.5mm solid var(--ink); padding-top:3mm; }
.capa .idx small { display:block; font-size:7pt; font-weight:700; letter-spacing:1pt; color:var(--moss); }
.capa .idx b { display:block; font-size:11pt; margin-top:1.4mm; }
.capa .idx span { display:block; font-size:8.2pt; color:var(--muted); margin-top:.8mm; line-height:1.35; }
.capa .tem { margin-top:10mm; display:grid; grid-template-columns:repeat(3,auto); gap:6mm; justify-content:start; font-size:9pt; color:var(--ink-2); }
.capa .tem b { font-family:var(--serif); font-weight:400; font-size:22pt; color:var(--moss); display:block; line-height:1; }
.capa .art { position:absolute; right:17mm; top:62mm; }

/* fecho */
.fecho h2 { font-size:34pt; margin-top:40mm; max-width:160mm; }
.fecho .lead { font-size:11.4pt; max-width:150mm; margin-top:6mm; }
.fecho .form2 { display:grid; grid-template-columns:42mm 1fr; gap:8mm; align-items:center; margin-top:16mm; border-top:.35mm solid var(--ink); padding-top:8mm; }
.fecho .qr { width:42mm; height:42mm; }
.fecho .btn { display:inline-block; margin-top:4mm; background:var(--moss); color:#FFFFFF; font-weight:700; font-size:10.4pt; padding:3mm 6mm; border-radius:8mm; text-decoration:none; }
.fecho .link2 { margin-top:10mm; font-size:9pt; color:var(--ink-2); }
.fecho .link2 a { color:var(--moss); font-weight:600; }
"""

e = H.escape
L = '<div class="lockup"><img src="logo.png" alt=""><span>Cauly</span></div>'


def top(tag):
    return f'<div class="top">{L}<span class="kick">{tag}</span></div>'


def foot(t, n):
    return f'<div class="foot"><span>{t}</span><span>@@{n}@@</span></div>'


def b(cls, txt, t, tick=True):
    return f'<div class="b {cls}">{e(txt)}<span class="t">{t}{TICK if cls == "out" and tick else ""}</span></div>'


def phone(foto, nome, inner, status="online"):
    return f'''<div class="phone"><div class="screen">
  <div class="sb"><span>9:41</span><span>&#9679;&#9679;&#9679;</span></div>
  <div class="wh">{BACK}<img src="{foto}" alt=""><div><b>{nome}</b><small>{status}</small></div></div>
  <div class="chat">{inner}</div>
  <div class="ib"><span>Mensagem</span><i>{SEND}</i></div></div></div>'''


P = []

# 1 capa
para = f'<div class="para">Preparado para {e(NOME)}</div>' if NOME else ""
capa_phone = phone("perfil-2.jpg", "Camila Martins",
    '<div class="dt">Véspera do retorno</div>' +
    b("out", "Oi, Camila. Amanhã às 15h é o nosso retorno. Você se comprometeu a levar o lanche da tarde pronto; traz como foi para a gente olhar junto.", "10:04") +
    b("in", "Levei todos os dias! Só sexta que não deu", "10:21") +
    '<div class="b in img"><img src="prato.jpg" alt=""><span class="t">10:22</span></div>')
P.append(f'''<section class="page capa">{L}
  <div style="max-width:100mm">
  <p class="kick" style="margin-top:22mm">Guia para nutricionistas clínicas</p>
  <h1 style="margin-top:5mm">Quatro dores do consultório e o que fazer <em>amanhã</em></h1>
  <p class="lead">Mensagens prontas para copiar, perguntas para a consulta e uma semana montada. Tudo baseado em estudos e no que mais funciona para quem atende.</p>
  {para}
  <div class="tem"><div><b>9</b>mensagens prontas</div><div><b>11</b>perguntas para a consulta</div><div><b>1</b>semana montada</div></div>
  </div>
  <div class="art">{capa_phone}</div>
  <div class="idx">
    <div><small>01</small><b>Tempo</b><span>a consulta que cabe na hora</span></div>
    <div><small>02</small><b>Retenção</b><span>mensagens que seguram a paciente</span></div>
    <div><small>03</small><b>Atendimento</b><span>perguntas que fazem ela lembrar</span></div>
    <div><small>04</small><b>Conteúdo</b><span>o que muda em 2027</span></div>
  </div>
  <div class="foot"><span>Funciona com qualquer software</span><span>cauly.co</span></div>
</section>''')

# 2 tempo
confirma = f"Oi, Mariana, tudo bem? Aqui é {ASSINA}. Confirmando sua consulta de quarta às 15h. Para a gente aproveitar melhor o tempo, me responde este questionário rápido até terça: seu-formulario.com/pre-consulta. Se precisar trocar, tenho quinta às 10h ou sexta às 14h."
auto = "Oi, obrigada pela mensagem. Eu respondo todas às 13h e às 17h30. Se for algo urgente sobre o seu plano, escreva URGENTE no começo."
tp = phone("perfil-1.jpg", "Mariana Alves",
    '<div class="dt">Segunda</div>' + b("out", confirma, "10:05") +
    b("in", "Oi! Confirmado sim. Já respondi o questionário", "10:12") +
    '<div class="dt">Hoje</div>' + b("in", "Bom dia, posso trocar a banana do lanche por outra fruta?", "08:47") +
    b("out", auto, "08:47") + '<div class="auto">resposta automática</div>')
P.append(f'''<section class="page">{top("01 · Tempo")}
  <h2>A consulta que <em>cabe</em> na hora</h2>
  <p class="lead">O que chega pronto antes da consulta é tempo que você não gasta digitando durante. Nos vídeos de consulta mais vistos do YouTube, o comentário mais curtido é de quem demora demais para atender.</p>
  <div class="num"><b>24%</b><p>menos faltas com um único lembrete por WhatsApp na véspera, num levantamento com 475 mil consultas.<small>Preprint medRxiv, 2026, Buenos Aires. Dado preliminar.</small></p></div>
  <div class="two">
    <div class="passos">
      <div class="passo"><i>1</i><div><b>Dois dias antes: confirmação com questionário</b><p>Ela responde em três minutos o que mudou, e você chega sabendo por onde começar.</p></div></div>
      <div class="passo"><i>2</i><div><b>Duas opções de troca na mesma mensagem</b><p>Quem não pode vir remarca na hora, em vez de sumir no dia.</p></div></div>
      <div class="passo"><i>3</i><div><b>Plano a partir de modelo</b><p>Guarde os três planos que você mais monta: quem come fora, quem acorda cedo, quem trabalha em turno. Parta deles, mude só o que a consulta pediu e entregue uma lista de substituição por grupo.</p></div></div>
      <div class="passo"><i>4</i><div><b>WhatsApp em duas janelas</b><p>Resposta automática avisando que você responde às 13h e às 17h30.</p></div></div>
    </div>
    <div>{tp}</div>
  </div>
  <div class="fonte">Fontes: lembretes reduzem faltas em 61 estudos (BMC Health Services Research, 2023); lembrete por WhatsApp cerca de 24 h antes, risco relativo 0,76 (medRxiv, 2026). Dicas: vídeos de consulta e de plano alimentar com mais views e comentários no YouTube, levantados pela Cauly em 17/11/2026.</div>
  {foot("Tempo", 2)}
</section>''')

# 3 tempo: formulário e ficha
esc = "".join(f'<span class="{"on" if i == 6 else ""}">{i}</span>' for i in range(11))
P.append(f'''<section class="page">{top("01 · Tempo")}
  <h2>O questionário que ela recebe</h2>
  <p class="lead">Seis perguntas, três minutos para ela. Monte no formulário que você já usa e mande o link junto com a confirmação.</p>
  <div class="browser"><div class="chrome"><div class="dots"><i></i><i></i><i></i></div><div class="url">seu-formulario.com/pre-consulta</div></div>
    <div class="form">
      <div class="ft"><b>Antes da sua consulta</b><span>Leva três minutos. Assim a consulta rende mais.</span></div>
      <div class="q"><label>1. O que mudou desde a última consulta?</label><div class="line">Comecei a treinar de manhã e o almoço mudou de horário</div></div>
      <div class="q"><label>2. O que foi mais fácil de seguir?</label><div class="line">O café da manhã</div></div>
      <div class="q"><label>3. O que não coube na sua rotina?</label><div class="line">O lanche da tarde no trabalho</div></div>
      <div class="q"><label>4. Fez algum exame novo? Pode anexar a foto.</label><div class="line">exame-outubro.jpg</div></div>
      <div class="q"><label>5. De 0 a 10, como está o seu sono?</label><div class="escala">{esc}</div></div>
      <div class="q"><label>6. O que você quer resolver nesta consulta?</label><div class="line">Parar de chegar morrendo de fome no jantar</div></div>
    </div>
  </div>
  <h3 style="margin-top:12mm">Ficha fechada em 10 minutos</h3>
  <p class="lead" style="margin-top:2mm">Cinco campos, preenchidos antes de chamar a próxima paciente.</p>
  <div class="ficha">
    <div><small>1</small>O que ela contou, com as palavras dela</div>
    <div><small>2</small>O que mudou: peso, exame, sintoma</div>
    <div><small>3</small>O que vocês combinaram</div>
    <div><small>4</small>O que checar no próximo retorno</div>
    <div><small>5</small>O que ficou pendente com você</div>
  </div>
  <div class="fonte">O comentário mais curtido do vídeo de passo a passo da consulta (51 mil views) é de quem demora muito para atender; outro diz que o questionário antes da consulta “facilita muito a minha vida”. Pesquisa Cauly no YouTube, 17/11/2026.</div>
  {foot("Tempo", 3)}
</section>''')

# 4 retenção: momentos + celular
rp = phone("perfil-2.jpg", "Camila Martins",
    '<div class="dt">Dia 1</div>' +
    b("out", f"Camila, o resumo do que combinamos:\n1) café da manhã com proteína\n2) lanche da tarde pronto na bolsa\n3) jantar até as 20h\nSe algo não couber na semana, me conta que a gente ajusta antes do retorno.", "18:30") +
    '<div class="dt">Dia 7</div>' +
    b("out", "Oi, Camila. Uma semana de plano: o que está sendo mais fácil e o que está pesando?", "10:02") +
    b("in", "O café da manhã está ótimo. O lanche da tarde eu ainda esqueço", "10:20"))
P.append(f'''<section class="page">{top("02 · Retenção")}
  <h2>Os momentos em que ela <em>some</em></h2>
  <p class="lead">Ela costuma desistir entre o primeiro e o terceiro retorno. Para cada momento, uma mensagem curta, pessoal e com data.</p>
  <div class="num"><b>17,7%</b><p>dos pacientes chegaram ao 2º retorno num ambulatório de nutrição clínica com 872 pacientes. No 1º retorno, foram 67,4%.<small>Estudo brasileiro em ambulatório universitário. É um estudo, não a média do país.</small></p></div>
  <div class="two">
    <div class="mom">
      <div><small>Dia 0</small><span><b>Retorno marcado antes de sair</b><p>A dica mais validada da pesquisa: a adesão subiu quando a nutri passou a marcar o próximo encontro na consulta e explicar que é um processo.</p></span></div>
      <div><small>Dia 1</small><span><b>Resumo do combinado</b><p>Por escrito, para ela consultar durante a semana.</p></span></div>
      <div><small>Dia 7</small><span><b>Check-in da semana</b><p>Uma pergunta aberta rende mais que “tudo certo?”.</p></span></div>
      <div><small>Dia 13</small><span><b>Véspera, com o compromisso dela</b><p>Citar o compromisso reduziu faltas de 21,1% para 14,2% num teste de mensagens.</p></span></div>
      <div><small>Dia 30</small><span><b>Quando ela começa a sumir</b><p>Parou de mandar foto, remarcou duas vezes, só responde “tudo certo”.</p></span></div>
      <div><small>Dia 45</small><span><b>Retorno vencido</b><p>Duas opções concretas, sem culpa.</p></span></div>
    </div>
    <div>{rp}</div>
  </div>
  <div class="fonte">Fontes: adesão às consultas de retorno em ambulatório universitário de nutrição clínica (Dialnet); teste A/B de mensagens da Clalit Health Services (PMC7310733); mensagens entre consultas, 2,28 kg a mais de perda de peso que o controle em 12 ensaios (Skinner et al., Obesity Reviews, 2020). Dica do Dia 0: comentário mais curtido do vídeo “O que fazer na consulta de retorno?”, Annie Bello.</div>
  {foot("Retenção", 4)}
</section>''')

# 5 retenção: mensagens para copiar
sig = f"\n{ASSINA}"
MS = [
  ("Antes de ela sair", "Combinado então: nosso próximo encontro é dia 2, às 15h. É nele que a gente ajusta o que não coube na sua rotina.", "Fale na consulta e mande por escrito logo depois."),
  ("Dia seguinte", "[Nome], o resumo do que combinamos: 1) [meta 1] 2) [meta 2] 3) [meta 3]. Se algo não couber na semana, me conta que a gente ajusta antes do retorno." + sig, "Até 80% do que é dito na consulta pode ser esquecido."),
  ("Dia 7", "Oi, [nome]. Uma semana de plano: o que está sendo mais fácil e o que está pesando?", "Se ela mandar foto, responda a foto antes de qualquer outra coisa."),
  ("Véspera do retorno", "Oi, [nome]. Amanhã às [hora] é o nosso retorno. Você se comprometeu a [meta dela]; traz como foi para a gente olhar junto.", "Use a meta com as palavras que ela usou."),
  ("Quando ela começa a sumir", "Oi, [nome], lembrei de você porque falamos de [algo que ela contou]. Como estão as coisas? Se a rotina apertou, a gente simplifica o plano para essa fase." + sig, "Cite algo pessoal: a viagem, o filho, o trabalho novo."),
  ("Retorno vencido", "Oi, [nome]. Seu retorno ficou para trás, e tudo bem. Tenho [opção 1] ou [opção 2] esta semana. Qual fica melhor para você?", "Duas opções são mais fáceis de responder que “quando você pode?”."),
]
cards = "".join(f'<div class="msg"><div class="q2">{q}</div>{b("out", m, "10:0" + str(i + 1))}<p>{n}</p></div>' for i, (q, m, n) in enumerate(MS))
P.append(f'''<section class="page">{top("02 · Retenção")}
  <h2>Seis mensagens para <em>copiar</em></h2>
  <p class="lead">Troque o que está entre colchetes e mande. Mensagens entre consultas ajudaram as pacientes a perder mais peso em 12 ensaios clínicos.</p>
  <div class="msgs">{cards}</div>
  <div class="fonte">Na versão on-line do guia, cada mensagem tem um botão de copiar: {GUIA}</div>
  {foot("Retenção", 5)}
</section>''')

# 6 atendimento
T = [("Abrir", "5 min", ["Da última vez você me contou que [frase dela]. Como ficou isso?", "O que mudou desde o nosso último encontro?"], "Leia a ficha dela cinco minutos antes de chamar."),
     ("Revisar", "10 min", ["De 0 a 10, quanto o plano coube na sua semana?", "O que foi mais fácil? O que pesou?", "Exame novo: o que é, o que mudou, o que fazer."], "Ponha o exame novo ao lado do anterior antes da consulta."),
     ("Ajustar", "20 min", ["Se a gente mudasse uma coisa só hoje, qual seria?", "O que pode dar errado nessa semana? E se acontecer, o que você faz?"], "Anote só as frases dela, com as palavras dela."),
     ("Fechar", "5 min", ["O que muda a partir de amanhã: uma coisa só.", "O que observar até o retorno.", "A data do próximo encontro, já marcada."], "Termine com a pergunta de checagem.")]
tempos = "".join(f'<div class="{"hl" if i == 2 else ""}"><b>{t}</b><small>{m}</small></div>' for i, (t, m, _, _) in enumerate(T))
falas = "".join(f'<div class="fala"><b>{t} · {m}</b><ol>{"".join(f"<li>{e(x)}</li>" for x in l)}</ol><p>{d}</p></div>' for t, m, l, d in T)
P.append(f'''<section class="page">{top("03 · Atendimento")}
  <h2>Perguntas que fazem ela se sentir <em>lembrada</em></h2>
  <p class="lead">Um retorno de 40 minutos em quatro tempos, com o que perguntar em cada um.</p>
  <div class="num"><b>80%</b><p>do que é dito numa consulta pode ser esquecido logo depois, e quase metade do que fica é lembrado errado.<small>Kessels, 2003, citado pela AHRQ, agência de qualidade em saúde dos EUA.</small></p></div>
  <div class="tempos">{tempos}</div>
  <div class="falas">{falas}</div>
  <div class="quote">“Esqueça o computador. Foque 100% da sua atenção no paciente enquanto ele fala.”<small>Annie Bello, no vídeo de atendimento nutricional com 65 mil views.</small></div>
  <div class="fonte">Fontes: AHRQ, Teach-Back; Kessels, 2003. Roteiros de consulta mais vistos e comentados no YouTube, levantados pela Cauly em 17/11/2026.</div>
  {foot("Atendimento", 6)}
</section>''')

# 7 atendimento: checagem e se/então
P.append(f'''<section class="page">{top("03 · Atendimento")}
  <h2>Antes de encerrar</h2>
  <p class="lead">Duas ferramentas para ela sair lembrando do plano: a pergunta de checagem e um plano “se… então”, escrito por ela.</p>
  <div class="two" style="grid-template-columns:1fr 1fr">
    <div>
      <h3>A pergunta de checagem</h3>
      <div class="msg" style="margin-top:4mm">{b("out", "Para eu ter certeza de que expliquei bem: como você vai fazer no almoço do trabalho a partir de amanhã?", "15:38")}</div>
      <div class="num" style="margin-top:6mm"><b>82%</b><p>de lembrança quando a paciente repete o plano com as palavras dela, contra 69% sem a pergunta.<small>Estudo EM-TeBa, International Journal of Emergency Medicine, 2020.</small></p></div>
    </div>
    <div>
      <h3>Plano “se… então”</h3>
      <div class="nota" style="margin-top:4mm"><small>Resumo da consulta · Mariana</small>
        <p><span class="se">Se</span> eu chegar com fome depois das 19h, <span class="se">então</span> como o lanche que deixei pronto antes de sair.</p>
        <p><span class="se">Se</span> esquecer a marmita, <span class="se">então</span> peço prato feito com arroz, feijão, proteína e salada.</p>
        <p><span class="se">Se</span> tiver almoço de família no domingo, <span class="se">então</span> começo pelo prato de salada.</p>
      </div>
      <p class="small" style="margin-top:3mm">Planos simples e específicos funcionam melhor que planos complexos, numa análise de 70 intervenções.</p>
    </div>
  </div>
  <h3 style="margin-top:12mm">Escreva com ela</h3>
  <div class="escreva">
    <span>Se ………………………………………………………… então ……………………………………………………………</span>
    <span>Se ………………………………………………………… então ……………………………………………………………</span>
    <span>Se ………………………………………………………… então ……………………………………………………………</span>
  </div>
  <h3 style="margin-top:12mm">Fechamento em três linhas</h3>
  <div class="ficha" style="grid-template-columns:repeat(3,1fr)">
    <div><small>1</small>O que muda a partir de amanhã: uma coisa só</div>
    <div><small>2</small>O que ela vai observar até o retorno</div>
    <div><small>3</small>A data do próximo encontro, já marcada</div>
  </div>
  <div class="fonte">Fontes: EM-TeBa (2020); Carrero et al., 2019, planos “se… então” para alimentação saudável (70 intervenções); Adriaanse et al., 2011.</div>
  {foot("Atendimento", 7)}
</section>''')

# 8 conteúdo
P.append(f'''<section class="page">{top("04 · Conteúdo")}
  <h2>O que muda no Instagram em <em>2027</em></h2>
  <p class="lead">O novo Código de Ética e de Conduta dos nutricionistas (Resolução CFN 856/2026) entra em vigor depois do adiamento da Resolução CFN 858/2026. Dá tempo de ajustar o perfil com calma.</p>
  <div class="data">23 jan 2027</div>
  <div class="regras">
    <div><h3>Não poste</h3><ul><li>Antes e depois de paciente</li><li>Promessa de resultado, como “perca 5 kg em 30 dias”</li><li>Imagem ou dados de quem você atende sem autorização</li></ul></div>
    <div><h3>Pede mais cuidado</h3><ul><li>Parceria ou marca declarada em todo post</li><li>Conteúdo feito com IA: o novo código tem uma seção sobre isso</li><li>O perfil vale como consultório para as regras</li></ul></div>
  </div>
  <div class="two" style="grid-template-columns:1fr 1fr; margin-top:9mm">
    <div><h3>Antes de publicar</h3><div class="check">
      <div><i></i>O post ensina algo que ela pode usar hoje</div><div><i></i>Não aparece paciente nem dado dela</div>
      <div><i></i>Não promete resultado</div><div><i></i>Marca ou parceria está declarada</div><div><i></i>Se usou IA, isso está claro</div></div></div>
    <div><h3>Uma tarde por semana</h3><div class="mom" style="margin-top:3mm">
      <div><small>Semana</small><span><p>Anote as perguntas que as pacientes repetem.</p></span></div>
      <div><small>Tarde</small><span><p>Escolha três e grave tudo em sequência. Edite e agende de uma vez.</p></span></div>
      <div><small>Formato</small><span><p>Carrossel para quem salva; Reels para chegar em quem ainda não te segue.</p></span></div></div></div>
  </div>
  <h3 style="margin-top:9mm">Seis pautas tiradas do próprio consultório</h3>
  <div class="pautas">
    <div><small>Carrossel</small>O que eu pergunto antes de montar o seu plano</div><div><small>Reels</small>Por que eu peço seus exames antigos</div>
    <div><small>Carrossel</small>O que acontece entre uma consulta e outra</div><div><small>Reels</small>Como ler um rótulo em 10 segundos</div>
    <div><small>Carrossel</small>O que fazer quando a semana sai do plano</div><div><small>Reels</small>A dúvida da semana no consultório</div>
  </div>
  <div class="fonte">Resumo a partir do CFN (Código de Ética e de Conduta do Nutricionista; Resoluções 856/2026 e 858/2026), Exame e Metrópoles (2026). O texto oficial em cfn.org.br é o que vale. Engajamento: Socialinsider, benchmarks do Instagram 2026.</div>
  {foot("Conteúdo", 8)}
</section>''')

# 9 semana (por último, a pedido do Diego)
H0, PX = 8, 15  # mm por hora


def ev(c, h0, h1, t, s=""):
    return f'<div class="ev {c}" style="top:{(h0 - H0) * PX + .3:.1f}mm;height:{(h1 - h0) * PX - .8:.1f}mm"><b>{t}</b>{s}</div>'


DIAS = ["Seg", "Ter", "Qua", "Qui", "Sex"]
AT = [False, True, False, True, False]
cols = []
for i, a in enumerate(AT):
    x = ev("al", 12, 13.25, "Almoço") + ev("wa", 13.25, 13.75, "WhatsApp") + ev("wa", 17.5, 18, "WhatsApp", "confirmar " + DIAS[i + 1].lower() if i < 4 else "fechar a semana")
    if a:
        x += ev("at", 8, 12, "Consultas", "4 · 50 min + ficha") + ev("at", 14, 17, "Consultas", "3 · 50 min + ficha") + ev("ge", 17, 17.5, "Fichas")
    elif i == 0:
        x += ev("ge", 8, 10, "Gestão", "agenda, cobranças, e-mails") + ev("co", 10, 12, "Gravar conteúdo", "os posts da semana") + ev("co", 14, 16, "Editar conteúdo", "cortar, legendar, agendar") + ev("ge", 16, 17.5, "Comentários e directs")
    elif i == 4:
        x += ev("pr", 8, 11, "Montar os planos", "das pacientes de quinta") + ev("pr", 11, 12, "Enviar os planos") + ev("ge", 14, 17.5, "Retenção e fechamento", "quem está sumindo, recibos, próxima semana")
    else:
        x += ev("pr", 8, 11, "Montar os planos", "das pacientes de terça") + ev("pr", 11, 12, "Enviar os planos", "com um áudio curto") + ev("pr", 14, 17.5, "Planos e ajustes", "retornos da semana")
    cols.append(f'<div class="col">{x}</div>')
hrs = "".join(f'<span style="top:{(h - H0) * PX}mm">{h}h</span>' for h in range(8, 19))
sub = ["gestão", "atende", "planos", "atende", "planos"]
dh = "".join(f'<div class="dh">{d}<span>{s}</span></div>' for d, s in zip(DIAS, sub))
titulo_ag = f"Agenda da semana · {e(NOME)}" if NOME else "Agenda da semana"
P.append(f'''<section class="page">{top("Para fechar · Sua semana")}
  <h2>As quatro dores numa <em>semana só</em></h2>
  <p class="lead">Exemplo para quem atende terça e quinta: os planos no dia seguinte a cada atendimento, o WhatsApp em duas janelas e uma manhã para conteúdo.</p>
  <div class="agenda"><div class="ag-top"><b>{titulo_ag}</b><span>consultas de 50 min + 10 min de ficha</span></div>
    <div class="ag"><div class="dh"></div>{dh}<div class="hrs">{hrs}</div>{"".join(cols)}</div>
    <div class="resumo"><span>Atender <b>14h</b></span><span>Planos <b>11,5h</b></span><span>Gestão e retenção <b>8h</b></span><span>WhatsApp <b>7,5h</b></span><span>Conteúdo <b>4h</b></span></div>
  </div>
  <div class="monte">
    <div><b>1</b>Marque os dias em que você atende</div><div><b>2</b>No dia seguinte a cada um, um bloco para os planos</div>
    <div><b>3</b>Almoço e duas janelas fixas de WhatsApp</div><div><b>4</b>Gestão, retenção e conteúdo no que sobrar</div>
  </div>
  {foot("Sua semana", 9)}
</section>''')

# 10 fecho
qr = re.sub(r"<\?xml.*?\?>", "", (AQUI / "qr.svg").read_text()).replace("<svg ", '<svg style="width:100%;height:100%" ', 1)
P.append(f'''<section class="page fecho">{L}
  <h2>As quatro dores têm uma coisa em comum: o contexto da paciente <em>na hora certa</em>.</h2>
  <p class="lead">A gente está desenvolvendo uma camada que deixa esse contexto pronto antes de cada consulta, junto com o software que você já usa. Um grupo pequeno de nutricionistas está testando.</p>
  <div class="form2"><div class="qr">{qr}</div>
    <div><h3>Entre na lista de espera</h3><p class="small" style="font-size:9pt; margin-top:2mm">Leva um minuto. Aponte a câmera para o código ou toque no botão. A gente avisa quando abrir para o seu software.</p>
      <a class="btn" href="{FORM}">Entrar na lista de espera</a></div></div>
  <p class="link2">Este guia também tem uma versão interativa, com botão de copiar em cada mensagem e a sua semana montada com os seus dias: <a href="{GUIA}">abrir o guia interativo</a>.</p>
  <div class="foot"><span>Funciona com qualquer software</span><span>cauly.co</span></div>
</section>''')

TOT = len(P)
P = [re.sub(r"@@(\d+)@@", lambda m: f"{int(m.group(1)):02d} / {TOT:02d}", p) for p in P]
doc = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Quatro dores do consultório · Cauly</title>
<link rel="stylesheet" href="../../../brand/tokens.css"><style>{CSS}</style></head><body>{"".join(P)}</body></html>'''
(AQUI / "guia.html").write_text(doc)
print("ok", TOT, "páginas", NOME or "(sem nome)")
