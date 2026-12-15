"""Gera index.html do guia "Quatro dores do consultório" (versão visual).

Uso: python3 gerar.py  → index.html; depois renderizar com Playwright (page.pdf, A4).
Ícones: Lucide (ISC), em icones/. Fotos: acervo (../../../cauly-acervo/foto/...).
"""
import re
from pathlib import Path

AQUI = Path(__file__).parent
FOTO = "../../../cauly-acervo/foto/"
QR = Path("/tmp/claude-0/-home-user/eca79794-89cc-54ea-9205-dfb11f0e955d/scratchpad/qr.svg")


def ic(nome, cls="ic"):
    s = (AQUI / "icones" / f"{nome}.svg").read_text()
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r'class="[^"]*"', f'class="{cls}"', s, count=1)
    s = re.sub(r'\s(width|height)="24"', "", s)
    return " ".join(s.split())


CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { background: var(--paper); color: var(--ink); font-family: var(--sans); -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 210mm; height: 297mm; position: relative; overflow: hidden; page-break-after: always; padding: 18mm 18mm 16mm; }
.page:last-child { page-break-after: auto; }
.ic { width: 5mm; height: 5mm; stroke-width: 1.8; flex: none; }
.lockup { display: flex; align-items: center; gap: 2.2mm; }
.lockup img { width: 6.5mm; height: 6.5mm; }
.lockup span { font-family: var(--serif); font-size: 14pt; }
.top { display:flex; justify-content: space-between; align-items: center; }
.tag { display:inline-flex; align-items:center; gap: 2mm; font-size: 7.6pt; font-weight: 600; letter-spacing: 1.4pt; text-transform: uppercase; color: var(--moss); }
.tag .ic { width: 4.2mm; height: 4.2mm; }
h2 { font-family: var(--serif); font-weight: 400; font-size: 30pt; line-height: 1.04; margin-top: 7mm; }
.sub { font-size: 10.5pt; color: var(--ink-2); margin-top: 3mm; line-height: 1.45; }
.foot { position: absolute; left: 18mm; right: 18mm; bottom: 10mm; display:flex; justify-content: space-between; font-size: 7.2pt; color: var(--muted); }

/* capa */
.capa { padding: 0; background: var(--night); color: var(--paper); }
.capa .foto { filter: grayscale(1) contrast(1.05); position:absolute; inset: 0 0 auto 0; height: 168mm; background-size: cover; background-position: center 35%; }
.capa .foto::after { content:""; position:absolute; inset:0; background: linear-gradient(180deg, rgba(14,14,14,.10) 0%, rgba(14,14,14,0) 40%, rgba(14,14,14,1) 100%); }
.capa .lockup { position:absolute; top: 16mm; left: 18mm; }
.capa .lockup span { color: var(--paper); }
.capa .txt { position:absolute; left: 18mm; right: 18mm; top: 150mm; }
.capa .kick { font-size: 7.6pt; letter-spacing: 1.6pt; text-transform: uppercase; color: var(--green-soft); font-weight: 600; }
.capa h1 { font-family: var(--serif); font-weight: 400; font-size: 50pt; line-height: 1; margin-top: 4mm; }
.capa h1 span { color: var(--green-soft); }
.capa .chips { display:grid; grid-template-columns: repeat(4,1fr); gap: 3mm; margin-top: 11mm; }
.capa .chip { border: .3mm solid var(--ink-2); border-radius: 3mm; padding: 4mm; }
.capa .chip .ic { width: 7mm; height: 7mm; color: var(--green-soft); stroke-width: 1.5; }
.capa .chip b { display:block; font-size: 10pt; margin-top: 3mm; }
.capa .chip small { display:block; font-size: 7.8pt; color: var(--green-soft); margin-top: 1mm; line-height: 1.35; }
.capa .rodape { position:absolute; left: 18mm; right: 18mm; bottom: 12mm; display:flex; justify-content: space-between; font-size: 7.6pt; color: var(--muted); }

/* calendário */
.cal { position: relative; margin-top: 7mm; display:grid; grid-template-columns: 11mm repeat(5, 1fr); column-gap: 1.6mm; }
.cal .dh { text-align: center; font-size: 7.6pt; font-weight: 700; letter-spacing: 1pt; text-transform: uppercase; padding-bottom: 2mm; border-bottom: .3mm solid var(--ink); }
.cal .dh small { display:block; font-weight: 500; letter-spacing: 0; text-transform: none; color: var(--muted); font-size: 6.8pt; margin-top: .5mm; }
.cal .col { position: relative; height: 150mm; background: repeating-linear-gradient(180deg, var(--border) 0 .15mm, transparent .15mm 15mm); }
.cal .hrs { position: relative; height: 150mm; }
.cal .hrs span { position:absolute; right: 1.5mm; font-size: 6.6pt; color: var(--muted); transform: translateY(-50%); }
.b { position:absolute; left: 0; right: 0; border-radius: 1.6mm; padding: 1.6mm 1.8mm; overflow: hidden; display:flex; flex-direction: column; gap: .8mm; }
.b .h { display:flex; align-items:center; gap: 1.2mm; font-size: 7.4pt; font-weight: 700; line-height: 1.15; }
.b .h .ic { width: 3.4mm; height: 3.4mm; stroke-width: 2; }
.b small { font-size: 6.6pt; line-height: 1.25; opacity: .85; }
.b.at, .sw.at { background: var(--green-soft); color: var(--ink); border-left: 1mm solid var(--moss); }
.b.pl, .sw.pl { background: var(--paper); color: var(--ink); border: .3mm solid var(--moss); }
.b.ge, .sw.ge { background: var(--surface); color: var(--ink); border-left: 1mm solid var(--muted); }
.b.wa, .sw.wa { background: var(--surface); color: var(--muted); }
.b.wa { padding: .6mm 1.6mm; justify-content: center; }
.b.wa .h { font-size: 6.6pt; font-weight: 600; }
.b.al, .sw.al { background: repeating-linear-gradient(135deg, var(--paper) 0 1.2mm, var(--surface) 1.2mm 2.4mm); color: var(--muted); border: .25mm solid var(--border); }
.b.al .h .ic { color: var(--muted); }
.b.co, .sw.co { background: var(--paper); color: var(--ink); border: .3mm dashed var(--moss); }
.b .h .ic { color: var(--moss); }
.b small { color: var(--ink-2); opacity: 1; }
.monte .montador { display:flex; align-items:center; gap: 1.6mm; margin-top: 2.4mm; background: var(--moss); color: var(--paper); font-weight: 600; font-size: 8pt; padding: 2mm 3.4mm; border-radius: 10mm; text-decoration: none; width: max-content; }
.monte .montador .ic { width: 3.6mm; height: 3.6mm; color: var(--paper); }
.b.curto { padding: .5mm 1.6mm; justify-content: center; }
.b.curto .h { font-size: 6.4pt; align-items: flex-start; }
.b.curto .h em { font-style: normal; font-weight: 500; }
.slots { display:flex; flex-direction: column; margin-top: .8mm; flex: 1; }
.slot { flex: 1; border-top: .25mm solid var(--paper); font-size: 6.6pt; color: var(--ink-2); display:flex; flex-direction: column; justify-content: center; gap: .3mm; white-space: nowrap; }
.slot b { font-weight: 700; color: var(--ink); margin-right: 1mm; }
.slot i { font-style: normal; color: var(--moss); font-size: 5.8pt; }
.legenda { display:flex; gap: 5mm; margin-top: 4mm; font-size: 7.4pt; color: var(--ink-2); }
.legenda span { display:flex; align-items:center; gap: 1.4mm; }
.legenda i { width: 4mm; height: 3.2mm; border-radius: .8mm; display:inline-block; }


.baixo { display:grid; grid-template-columns: 1.1fr 1fr; gap: 9mm; margin-top: 6mm; }
.monte .tt { font-size: 7.2pt; letter-spacing: 1.3pt; text-transform: uppercase; color: var(--muted); font-weight: 600; margin-bottom: 2mm; }
.ms { display:flex; gap: 2.4mm; align-items:center; font-size: 8.2pt; padding: 1.6mm 0; border-bottom: .2mm solid var(--border); }
.ms span { width: 5mm; height: 5mm; border-radius: 50%; background: var(--green-soft); color: var(--moss); font-weight: 700; font-size: 7.4pt; display:flex; align-items:center; justify-content:center; flex: none; }
.barras .tt { font-size: 7.2pt; letter-spacing: 1.3pt; text-transform: uppercase; color: var(--muted); font-weight: 600; margin-bottom: 3mm; }
.barra { display:grid; grid-template-columns: 22mm 1fr 12mm; align-items:center; gap: 2mm; margin-top: 2.2mm; font-size: 8pt; }
.barra .trilho { height: 4.2mm; background: var(--surface); border-radius: 1mm; overflow: hidden; }
.barra .fill { height: 100%; border-radius: 1mm; box-sizing: border-box; }
.barra b { text-align: right; font-size: 8pt; }
.regras2 { display:grid; grid-template-columns: 1fr 1fr; gap: 4mm 4mm; }
/* regras com ícone */
.regras { display:grid; grid-template-columns: repeat(4,1fr); gap: 4mm; margin-top: 6mm; }
.regra { display:flex; gap: 2.4mm; align-items: flex-start; }
.regra .bola { width: 9mm; height: 9mm; border-radius: 50%; background: var(--green-soft); display:flex; align-items:center; justify-content:center; flex: none; color: var(--moss); }
.regra .bola .ic { width: 4.6mm; height: 4.6mm; }
.regra p { font-size: 8.2pt; line-height: 1.35; color: var(--ink-2); }
.regra p b { display:block; color: var(--ink); font-size: 8.6pt; }

/* retenção */
.jornada { position: relative; margin-top: 8mm; height: 74mm; }
.jornada svg.curva { position:absolute; inset: 0; width: 100%; height: 100%; }
.no { position:absolute; width: 38mm; text-align: center; transform: translateX(-50%); }
.no .dot { width: 13mm; height: 13mm; border-radius: 50%; margin: 0 auto; display:flex; align-items:center; justify-content:center; background: var(--paper); color: var(--moss); border: .5mm solid var(--moss); }
.no .dot .ic { width: 6mm; height: 6mm; }
.no.m .dot { background: var(--moss); }
.no b { display:block; font-size: 6.8pt; letter-spacing: 1.1pt; text-transform: uppercase; color: var(--muted); margin-top: 2mm; }
.no strong { display:block; font-family: var(--serif); font-weight: 400; font-size: 14pt; margin-top: .6mm; }
.no small { display:block; font-size: 7.8pt; line-height: 1.35; color: var(--ink-2); margin-top: 1mm; }
.risco { position:absolute; font-size: 7.2pt; font-weight: 700; letter-spacing: 1.1pt; text-transform: uppercase; color: var(--moss); }
.sinais { display:grid; grid-template-columns: repeat(4,1fr); gap: 3mm; margin-top: 5mm; }
.sinal { border-top: .3mm solid var(--ink); padding-top: 3mm; }
.sinal .ic { width: 6mm; height: 6mm; color: var(--ink); stroke-width: 1.6; }
.sinal p { font-size: 8.4pt; line-height: 1.35; margin-top: 2.4mm; color: var(--ink); font-weight: 600; }
.acao { display:grid; grid-template-columns: 1fr 1.1fr; gap: 6mm; margin-top: 7mm; align-items: center; }
.acao .lista div { display:flex; gap: 2.4mm; align-items:center; font-size: 8.8pt; padding: 2.2mm 0; border-bottom: .2mm solid var(--border); }
.acao .lista .ic { width: 4.4mm; height: 4.4mm; color: var(--moss); }
.phone { background: var(--surface); border-radius: 4mm; padding: 4mm; border: .25mm solid var(--border); }
.phone .who { font-size: 7pt; color: var(--muted); margin-bottom: 2mm; display:flex; align-items:center; gap: 1.5mm; }
.phone .who i { width: 5mm; height: 5mm; border-radius: 50%; background: var(--moss); display:inline-block; }
.msgb { background: var(--green-soft); border-radius: 2.4mm 2.4mm .6mm 2.4mm; padding: 2.6mm 3mm; font-size: 8.4pt; line-height: 1.4; margin-left: 8mm; color: var(--ink); }
.msgb + .msgb { margin-top: 2mm; }
.msgb small { display:block; text-align: right; font-size: 6pt; color: var(--muted); margin-top: 1mm; }


.road { margin-top: 9mm; }
.road .linha { position: relative; height: 26mm; margin-top: 3mm; }
.road .linha::before { content:""; position:absolute; left: 0; right: 0; top: 4mm; height: .5mm; background: var(--moss); }
.road .pt { position:absolute; top: 0; width: 26mm; transform: translateX(-50%); text-align:center; }
.road .pt i { display:block; width: 8.5mm; height: 8.5mm; border-radius: 50%; background: var(--paper); border: .5mm solid var(--moss); margin: 0 auto; }
.road .pt.f i { background: var(--moss); border-color: var(--moss); }
.road .pt b { display:block; font-size: 7pt; letter-spacing: 1pt; text-transform: uppercase; color: var(--moss); margin-top: 1.6mm; }
.road .pt span { display:block; font-size: 8pt; line-height: 1.3; margin-top: .6mm; }
/* atendimento */
.at-grid { display:grid; grid-template-columns: 62mm 1fr; gap: 8mm; margin-top: 8mm; }
.fotoat { filter: grayscale(1) contrast(1.05); height: 106mm; border-radius: 3mm; background-size: cover; background-position: 40% center; }
.donut { position: relative; width: 66mm; height: 66mm; margin: 0 auto; }
.dleg { display:grid; grid-template-columns: 1fr 1fr; gap: 3mm 4mm; margin-top: 6mm; }
.dleg div { display:flex; gap: 2mm; font-size: 7.8pt; line-height: 1.3; color: var(--ink-2); }
.dleg i { width: 3mm; height: 3mm; border-radius: .8mm; flex: none; margin-top: .6mm; }
.dleg b { display:block; font-size: 9pt; color: var(--ink); }
.dleg em { font-style: normal; color: var(--moss); font-weight: 700; font-size: 7.4pt; }
.donut svg { width: 100%; height: 100%; }
.donut .centro { position:absolute; inset: 0; display:flex; flex-direction: column; align-items:center; justify-content:center; text-align:center; }
.donut .centro b { font-family: var(--serif); font-size: 22pt; font-weight: 400; }
.donut .centro small { font-size: 7.2pt; color: var(--muted); letter-spacing: 1pt; text-transform: uppercase; }
.dlab { position:absolute; width: 34mm; font-size: 7.6pt; line-height: 1.3; color: var(--ink-2); }
.dlab b { display:block; font-size: 9pt; color: var(--ink); }
.dlab em { font-style: normal; color: var(--moss); font-weight: 700; }
.prep { margin-top: 8mm; background: var(--green-soft); color: var(--ink); border-radius: 3mm; padding: 5mm 6mm; }
.prep .t { display:flex; align-items:center; gap: 2.4mm; font-size: 7.6pt; letter-spacing: 1.3pt; text-transform: uppercase; color: var(--moss); font-weight: 600; }
.prep .row { display:grid; grid-template-columns: repeat(5,1fr); gap: 2mm; margin-top: 4mm; }
.prep .p { text-align:center; position: relative; }
.prep .p .ic { width: 7mm; height: 7mm; color: var(--moss); stroke-width: 1.5; }
.prep .p b { display:block; font-size: 8.6pt; margin-top: 2mm; }
.prep .p small { display:block; font-size: 6.8pt; color: var(--ink-2); margin-top: .6mm; }
.prep .p .n { position:absolute; top: -1mm; left: 50%; margin-left: 4mm; font-size: 6.4pt; background: var(--moss); border-radius: 50%; width: 3.8mm; height: 3.8mm; display:flex; align-items:center; justify-content:center; color: var(--paper); }

/* conteúdo */
.fluxo { display:grid; grid-template-columns: 1fr 6mm 1fr 6mm 1fr 6mm 1fr; align-items: center; margin-top: 9mm; }
.passo { text-align:center; }
.passo .q { width: 17mm; height: 17mm; border-radius: 4mm; background: var(--green-soft); color: var(--moss); display:flex; align-items:center; justify-content:center; margin: 0 auto; }
.passo .q .ic { width: 8mm; height: 8mm; stroke-width: 1.5; }
.passo b { display:block; font-size: 9pt; margin-top: 2.4mm; }
.passo small { display:block; font-size: 7.4pt; color: var(--muted); margin-top: .6mm; line-height: 1.3; }
.seta { color: var(--muted); display:flex; justify-content:center; }
.seta .ic { width: 4.6mm; height: 4.6mm; }
.semana { display:grid; grid-template-columns: repeat(5,1fr); gap: 2mm; margin-top: 9mm; }
.dia { border-top: .3mm solid var(--ink); padding-top: 2mm; min-height: 30mm; }
.dia > span { font-size: 7.2pt; font-weight: 700; letter-spacing: 1pt; text-transform: uppercase; }
.post { margin-top: 2mm; border-radius: 2mm; padding: 2.4mm; font-size: 7.6pt; line-height: 1.3; }
.post b { display:flex; align-items:center; gap: 1.2mm; font-size: 8pt; }
.post b .ic { width: 3.4mm; height: 3.4mm; }
.post.e { background: var(--moss); color: var(--paper); }
.post.bt { background: var(--green-soft); color: var(--ink); border-left: 1mm solid var(--moss); }
.post.r { background: var(--green-soft); }
.post.g { background: var(--paper); border: .35mm dashed var(--moss); color: var(--ink-2); }
.pautas { display:grid; grid-template-columns: 1fr 1fr 1fr; gap: 2.6mm; margin-top: 4mm; }
.pauta { border: .25mm solid var(--border); border-radius: 2.2mm; padding: 2.8mm; font-size: 8.2pt; line-height: 1.35; display:flex; gap: 2mm; }
.pauta .ic { width: 4mm; height: 4mm; color: var(--moss); margin-top: .3mm; }
.foodband { filter: grayscale(1) contrast(1.05); height: 40mm; border-radius: 3mm; background-size: cover; background-position: center 60%; margin-top: 7mm; position: relative; }
.foodband::after { content:''; position:absolute; inset:0; border-radius:3mm; background: linear-gradient(to top, rgba(14,14,14,.75), rgba(14,14,14,0) 60%); }
.foodband p { z-index:1; position:absolute; left: 5mm; bottom: 4mm; right: 5mm; font-size: 11pt; color: var(--paper); font-weight: 600; text-shadow: 0 .3mm 2mm rgba(0,0,0,.4); }
.etica { display:flex; gap: 2.4mm; align-items:center; font-size: 7.8pt; color: var(--muted); margin-top: 5mm; }
.etica .ic { width: 4mm; height: 4mm; color: var(--moss); }
.mini { font-size: 7.2pt; letter-spacing: 1.3pt; text-transform: uppercase; color: var(--muted); font-weight: 600; margin-top: 8mm; }

/* final */
.final { background: var(--night); color: var(--paper); }
.final .lockup span { color: var(--paper); }
.final .fotof { filter: grayscale(1) contrast(1.05); height: 92mm; border-radius: 3mm; background-size: cover; background-position: center 30%; margin-top: 10mm; opacity: .92; }
.final h2 { color: var(--paper); font-size: 28pt; margin-top: 9mm; }
.final h2 span { color: var(--green-soft); }
.final .sub { color: var(--green-soft); max-width: 150mm; }
.final .form { display:grid; grid-template-columns: 40mm 1fr; gap: 8mm; align-items:center; margin-top: 11mm; border-top: .25mm solid var(--ink-2); padding-top: 8mm; }
.final .qr { width: 40mm; height: 40mm; background: var(--paper); padding: 3mm; border-radius: 2.4mm; }
.final .form b { font-size: 13pt; }
.final .form p { font-size: 9.4pt; color: var(--green-soft); margin-top: 2mm; line-height: 1.45; }
.final .btn { display:inline-block; margin-top: 4mm; background: var(--green-soft); color: var(--ink); font-weight: 600; font-size: 10pt; padding: 2.6mm 5mm; border-radius: 10mm; text-decoration: none; }
.final .passos3 { display:flex; gap: 4mm; margin-top: 4mm; font-size: 8pt; color: var(--paper); }
.final .passos3 span { display:flex; align-items:center; gap: 1.4mm; }
.final .passos3 .ic { width: 4mm; height: 4mm; color: var(--green-soft); }
"""

L = '<div class="lockup"><img src="../../brand/logo/cauly-logo-mark.png" alt=""><span>Cauly</span></div>'
LL = '<div class="lockup"><img src="../../brand/logo/cauly-logo-mark-light.png" alt=""><span>Cauly</span></div>'


def top(icone, txt):
    return f'<div class="top">{L}<span class="tag">{ic(icone)}{txt}</span></div>'


def foot(t, n):
    return f'<div class="foot"><span>{t}</span><span>{n:02d} / 06</span></div>'


# ---------- calendário ----------
H0, H1, HMM = 8, 18, 150 / 10  # 8h às 18h em 150 mm
HORAS = {}


def y(h):
    return (h - H0) * HMM


def bloco(cls, h0, h1, icone, titulo, faz="", consultas=0):
    if cls != "al":
        HORAS[cls] = HORAS.get(cls, 0) + (h1 - h0)
    curto = h1 - h0 <= 0.5
    inner = f'<div class="h">{ic(icone)}<span>{titulo}' + (f'<em> · {faz}</em>' if curto and faz else "") + '</span></div>'
    if faz and not curto:
        inner += f"<small>{faz}</small>"
    if consultas:
        inner += '<div class="slots">' + "".join(
            f'<div class="slot"><span><b>{int(h0 + k)}h</b> Consulta {k+1}</span><i>+10 min para a ficha</i></div>' for k in range(consultas)) + "</div>"
    return f'<div class="b {cls}{" curto" if curto else ""}" style="top:{y(h0):.2f}mm;height:{(h1-h0)*HMM-0.9:.2f}mm">{inner}</div>'


def MEIO():
    return [bloco("al", 12, 13.25, "utensils", "Pausa para almoço", ""),
            bloco("wa", 13.25, 14, "message-circle", "WhatsApp", "responder tudo da manhã de uma vez")]


def FIM(txt):
    return bloco("wa", 17.5, 18, "message-circle", "WhatsApp", txt)


def ATENDE(amanha):
    return [bloco("at", 8, 12, "stethoscope", "Consultas da manhã", "8h às 12h", consultas=4), *MEIO(),
            bloco("at", 14, 17, "stethoscope", "Consultas da tarde", "14h às 17h", consultas=3),
            bloco("at", 17, 17.5, "file-text", "Fichas do dia", "pendências"),
            FIM(f"confirmar {amanha}")]


dias = {
    "Segunda": [bloco("ge", 8, 12, "wallet", "Gestão", "pagar e cobrar, conferir a agenda da semana, responder e-mails e organizar o consultório"),
                *MEIO(),
                bloco("co", 14, 17.5, "video", "Gravar conteúdo", "todos os posts da semana, um atrás do outro, com roteiro em tópicos"),
                FIM("confirmar terça")],
    "Terça": ATENDE("quarta"),
    "Quarta": [bloco("pl", 8, 11, "clipboard-pen", "Montar os planos", "das pacientes de terça, todos em sequência"),
               bloco("pl", 11, 12, "send", "Enviar os planos", "com um áudio curto explicando"),
               *MEIO(),
               bloco("co", 14, 16.5, "scissors", "Editar conteúdo", "cortar, legendar e agendar os posts da semana"),
               bloco("co", 16.5, 17.5, "messages-square", "Comentários", "responder quem interagiu e os directs"),
               FIM("confirmar quinta")],
    "Quinta": ATENDE("sexta"),
    "Sexta": [bloco("pl", 8, 11, "clipboard-pen", "Montar os planos", "das pacientes de quinta, todos em sequência"),
              bloco("pl", 11, 12, "send", "Enviar os planos", "com um áudio curto explicando"),
              *MEIO(),
              bloco("ge", 14, 17.5, "heart-handshake", "Retenção, financeiro e fechamento",
                    "mensagem para quem está sumindo, receber e emitir recibos, fechar o caixa e a agenda da próxima semana"),
              FIM("fechar a semana")],
}
subs = {"Segunda": "organizar e criar", "Terça": "atender", "Quarta": "prescrever e editar", "Quinta": "atender",
        "Sexta": "prescrever e cuidar"}
hrs = "".join(f'<span style="top:{y(h):.2f}mm">{h}h</span>' for h in range(8, 19))
cal = '<div class="cal"><div></div>' + "".join(
    f'<div class="dh">{d}<small>{subs[d]}</small></div>' for d in dias) + f'<div class="hrs">{hrs}</div>' + "".join(
    f'<div class="col">{"".join(bs)}</div>' for bs in dias.values()) + "</div>"
TIPOS = [("at", "Atender", "consultas, preparo e fichas"), ("pl", "Prescrever", "planos de uma vez"),
         ("ge", "Gerir e cuidar", "gestão, estudo, retenção"), ("wa", "Responder", "WhatsApp em 2 janelas"),
         ("co", "Conteúdo", "gravar e agendar")]
LEG = TIPOS + [("al", "Almoço", "")]
legenda = '<div class="legenda">' + "".join(f'<span><i class="sw {c}"></i>{n}</span>' for c, n, _ in LEG) + "</div>"


def fmt(h):
    hh, mm = int(h), round((h - int(h)) * 60)
    return f"{hh}h" + (f"{mm:02d}" if mm else "")


tot = sum(HORAS.values())
bars = "".join(
    f'<div class="barra"><span>{n}</span><div class="trilho"><div class="fill" style="background:var(--moss);width:{HORAS[c]/max(HORAS.values())*100:.1f}%"></div></div><b>{fmt(HORAS[c])}</b></div>'
    for c, n, _ in TIPOS)


def regra(icone, t, d):
    return f'<div class="regra"><div class="bola">{ic(icone)}</div><p><b>{t}</b>{d}</p></div>'


P = []
foto_capa = FOTO + "chatgpt/perguntas-13-capa.jpg"
P.append(f'''<section class="page capa">
  <div class="foto" style="background-image:url('{foto_capa}')"></div>
  {LL}
  <div class="txt">
    <div class="kick">Guia para nutricionistas clínicas · com mensagens e perguntas prontas para copiar</div>
    <h1>Quatro dores do consultório e o que fazer <span>amanhã</span></h1>
    <div class="chips">
      <div class="chip">{ic("clock")}<b>Tempo</b><small>uma semana em que tudo cabe</small></div>
      <div class="chip">{ic("heart-handshake")}<b>Retenção</b><small>os retornos que seguram a paciente</small></div>
      <div class="chip">{ic("stethoscope")}<b>Atendimento</b><small>a consulta em quatro tempos</small></div>
      <div class="chip">{ic("camera")}<b>Conteúdo</b><small>o consultório vira pauta</small></div>
    </div>
  </div>
  <div class="rodape"><span>Funciona com qualquer software</span><span>cauly.co</span></div>
</section>''')

P.append(f'''<section class="page">{top("clock", "01 · Tempo")}
  <h2>Sua semana em blocos</h2>
  <p class="sub">Cada bloco diz o que fazer naquele horário. As consultas ficam protegidas.</p>
  {cal}{legenda}
  <div class="baixo">
    <div class="barras"><div class="tt">Onde vão as horas desta semana</div>{bars}</div>
    <div class="monte"><div class="tt">Monte a sua</div>
      <div class="ms"><span>1</span>Marque os dias em que você atende</div>
      <div class="ms"><span>2</span>No dia seguinte a cada um, um bloco para os planos</div>
      <div class="ms"><span>3</span>Almoço e duas janelas fixas de WhatsApp</div>
      <div class="ms"><span>4</span>Gestão, retenção e conteúdo no que sobrar</div>
      <a class="montador" href="https://claude.ai/artifact/9kkBY5gWVmkQ5B8a2UmSZ3">{ic("mouse-pointer-click")}Monte a sua arrastando os blocos</a>
    </div>
  </div>
  {foot("Exemplo para quem atende dois dias por semana, com consultas de 50 minutos.", 2)}
</section>''')

# retenção: jornada com curva
curva = '''<svg class="curva" viewBox="0 0 174 92" preserveAspectRatio="none">
  <rect x="40" y="0" width="98" height="66" fill="#DDE3D7" rx="2"/>
  <line x1="12" y1="22" x2="162" y2="22" stroke="#000000" stroke-width=".35"/>
</svg>'''
nos = [(7, "flag", "1ª consulta", "Começo", "Plano e metas", ""),
       (34, "refresh-ccw", "1º retorno", "Ajustar", "O que não coube na rotina", "m"),
       (64, "trending-up", "2º retorno", "Mostrar progresso", "A primeira evolução concreta", "m"),
       (93, "target", "3º retorno", "Dar autonomia", "A próxima fase com você", "m")]
nos_html = "".join(
    f'<div class="no {c}" style="left:{x}%;top:15mm">'
    f'<div class="dot">{ic(i)}</div><b>{k}</b><strong>{t}</strong><small>{d}</small></div>' for x, i, k, t, d, c in nos)
P.append(f'''<section class="page">{top("heart-handshake", "02 · Retenção")}
  <h2>Os três primeiros retornos decidem se ela fica</h2>
  <p class="sub">Cada um tem um trabalho diferente. A faixa verde é onde ela mais some.</p>
  <div class="jornada">{curva}{nos_html}
    <div class="risco" style="left:31%;top:58mm">Zona de risco · entre o 1º e o 3º retorno</div>
  </div>
  <div class="tag" style="margin-top:4mm">Sinais de que ela vai sumir</div>
  <div class="sinais">
    <div class="sinal">{ic("message-circle-off")}<p>Parou de mandar fotos e mensagens</p></div>
    <div class="sinal">{ic("refresh-ccw")}<p>Remarcou o retorno mais de uma vez</p></div>
    <div class="sinal">{ic("message-square-text")}<p>Só responde "tudo certo"</p></div>
    <div class="sinal">{ic("clock")}<p>"A rotina está uma loucura"</p></div>
  </div>
  <div class="acao">
    <div class="lista">
      <div class="tag" style="padding:0 0 1mm;border:0">O que fazer na hora</div>
      <div>{ic("message-circle")}Mensagem pessoal, citando algo dela</div>
      <div>{ic("sparkles")}Um ajuste rápido, sem esperar o retorno</div>
      <div>{ic("target")}Uma meta mais simples</div>
      <div>{ic("calendar-check")}Próximo horário marcado antes de sair</div>
    </div>
    <div class="phone"><div class="who"><i></i>Você · sexta, 30 min para isso</div>
      <div class="msgb">Lembrei de você porque falamos da viagem. Como estão as coisas por aí?<small>14:32</small></div>
      <div class="msgb">Se quiser, a gente ajusta o plano para essa fase.<small>14:32</small></div>
    </div>
  </div>
  <div class="road"><div class="tag">Entre uma consulta e outra · exemplo com retorno em 14 dias</div><div class="linha"><div class="pt f" style="left:4%"><i></i><b>Dia 0</b><span>Consulta</span></div><div class="pt " style="left:20%"><i></i><b>Dia 1</b><span>Plano enviado</span></div><div class="pt " style="left:40%"><i></i><b>Dia 7</b><span>Check-in da semana</span></div><div class="pt " style="left:60%"><i></i><b>Dia 13</b><span>Véspera: foto de um prato</span></div><div class="pt f" style="left:80%"><i></i><b>Dia 14</b><span>Retorno</span></div><div class="pt " style="left:96%"><i></i><b>Dia 15</b><span>Resumo do combinado</span></div></div></div>
  {foot("Retenção", 3)}
</section>''')

# atendimento: donut
import math


def arco(a0, a1, r=40, cx=50, cy=50):
    p0 = (cx + r * math.sin(math.radians(a0)), cy - r * math.cos(math.radians(a0)))
    p1 = (cx + r * math.sin(math.radians(a1)), cy - r * math.cos(math.radians(a1)))
    large = 1 if a1 - a0 > 180 else 0
    return f"M{p0[0]:.2f} {p0[1]:.2f} A{r} {r} 0 {large} 1 {p1[0]:.2f} {p1[1]:.2f}"


seg = [(0, 5, "#697064"), (5, 15, "#DDE3D7"), (15, 35, "#606A57"), (35, 40, "#D8D5CC")]
paths = "".join(
    f'<path d="{arco(a*9+1.5, b*9-1.5)}" fill="none" stroke="{c}" stroke-width="13"/>' for a, b, c in seg)
donut = f'''<div class="donut"><svg viewBox="0 0 100 100">{paths}</svg>
  <div class="centro"><small>Retorno</small><b>40 min</b><small>exemplo</small></div>
</div>
<div class="dleg">
  <div><i style="background:#697064"></i><span><em>5 min</em><b>Abrir</b>com algo que ela contou</span></div>
  <div><i style="background:#DDE3D7"></i><span><em>10 min</em><b>Revisar</b>a meta anterior</span></div>
  <div><i style="background:#606A57"></i><span><em>20 min</em><b>Ajustar</b>uma coisa só</span></div>
  <div><i style="background:#D8D5CC"></i><span><em>5 min</em><b>Fechar</b>resumo e próximo passo</span></div>
</div>'''
prep = [("clipboard-pen", "Conduta", "o que combinaram"), ("message-circle", "Conversa", "o que ela contou"),
        ("flask-conical", "Exames", "o que mudou"), ("lightbulb", "3 perguntas", "para abrir"),
        ("target", "1 meta", "para hoje")]
prep_html = "".join(
    f'<div class="p"><span class="n">{k+1}</span>{ic(i)}<b>{t}</b><small>{s}</small></div>' for k, (i, t, s) in enumerate(prep))
P.append(f'''<section class="page">{top("stethoscope", "03 · Atendimento")}
  <h2>O retorno em quatro tempos</h2>
  <p class="sub">Ela percebe na primeira pergunta se você lembra dela.</p>
  <div class="at-grid">
    <div class="fotoat" style="background-image:url('{FOTO}chatgpt/perguntas-09-n.jpg')"></div>
    <div style="position:relative">{donut}</div>
  </div>
  <div class="regras" style="grid-template-columns:repeat(3,1fr);margin-top:7mm">
    {regra("flask-conical", "Exame ao lado do anterior", "O que é, o que mudou, o que fazer")}
    {regra("notebook-pen", "A frase dela na ficha", "Com as palavras da paciente")}
    {regra("timer", "10 min depois", "Ficha fechada antes da próxima")}
  </div>
  <div class="prep"><div class="t">{ic("timer")}5 minutos antes de chamar a paciente</div><div class="row">{prep_html}</div></div>
  {foot("Atendimento · tempos de exemplo para um retorno de 40 minutos", 4)}
</section>''')

# conteúdo
fluxo = [("message-square-text", "Ela pergunta", "na consulta ou no WhatsApp"),
         ("notebook-pen", "Você anota", "sem identificar ninguém"),
         ("lightbulb", "Vira pauta", "pergunta repetida é post"),
         ("video", "Segunda à tarde", "grava os 3 da semana")]
seta = f'<div class="seta">{ic("arrow-right")}</div>'
fl = seta.join(f'<div class="passo"><div class="q">{ic(i)}</div><b>{t}</b><small>{s}</small></div>' for i, t, s in fluxo)
semana = f'''<div class="semana">
  <div class="dia"><span>Seg</span><div class="post e"><b>{ic("book-open")}Educa</b>responde uma dúvida</div><div class="post g"><b>{ic("video")}Gravar</b>os posts da semana</div></div>
  <div class="dia"><span>Ter</span></div>
  <div class="dia"><span>Qua</span><div class="post bt"><b>{ic("camera")}Bastidor</b>como você trabalha</div><div class="post g"><b>{ic("scissors")}Editar</b>e agendar</div></div>
  <div class="dia"><span>Qui</span></div>
  <div class="dia"><span>Sex</span><div class="post r"><b>{ic("coffee")}Rotina</b>algo para aplicar hoje</div></div>
</div>'''
pautas = ["A pergunta que mais ouvi esta semana", "O que eu olho primeiro num exame novo",
          "Como eu preparo um retorno", "Três trocas para quem janta tarde",
          "Fruta à noite: a resposta curta", "Marmitas da semana em uma tarde"]
pa = "".join(f'<div class="pauta">{ic("lightbulb")}<span>{p}</span></div>' for p in pautas)
P.append(f'''<section class="page">{top("camera", "04 · Conteúdo")}
  <h2>O consultório já é a sua pauta</h2>
  <p class="sub">Três posts por semana, gravados de uma vez só.</p>
  <div class="fluxo">{fl}</div>
  <div class="mini">A semana no feed</div>
  {semana}
  <div class="mini">Seis pautas para começar</div>
  <div class="pautas">{pa}</div>
  <div class="foodband" style="background-image:url('{FOTO}pexels/14909542-q.jpg')"><p>Mostre o prato de verdade, não o perfeito.</p></div>
  <div class="etica">{ic("list-checks")}Código de Ética: sem antes e depois de paciente, sem promessa de resultado, sem expor quem você atende.</div>
  {foot("Conteúdo", 5)}
</section>''')

qr = re.sub(r"<\?xml.*?\?>", "", QR.read_text()).replace("<svg ", '<svg style="width:100%;height:100%" ', 1)
P.append(f'''<section class="page final">{LL}
  <div class="fotof" style="background-image:url('{FOTO}chatgpt/perguntas-05-n.jpg')"></div>
  <h2>As quatro dores têm uma coisa em comum: o contexto da paciente <span>na hora certa</span>.</h2>
  <p class="sub">Estamos desenvolvendo uma camada que deixa esse contexto pronto antes de cada consulta, junto com o software que você já usa.</p>
  <div class="form"><div class="qr">{qr}</div>
    <div><b>Entre na lista de espera</b><p>Um grupo pequeno de nutricionistas está testando. Deixe seu nome e o software que você usa.</p>
      <a class="btn" href="https://docs.google.com/forms/d/e/1FAIpQLScqlmkkF1D8UuJVKxBmPZtAdtnCvqKcDfRP0cEjgrCEPLHtiw/viewform">Entrar na lista de espera</a>
      <div class="passos3"><span>{ic("camera")}Toque ou aponte a câmera</span><span>{ic("file-text")}Preencha em 1 min</span><span>{ic("send")}A gente te avisa</span></div></div>
  </div>
</section>''')

# ---------- v2: páginas "Na prática" (pesquisa 17/11: captacao/pesquisa/2026-11-17-dicas-nutri.md, v2-plano.md) ----------
CSS_KIT = """
.stat { display:grid; grid-template-columns: 50mm 1fr; gap: 6mm; align-items:center; margin-top: 6mm; padding: 4.5mm 0; border-top: .3mm solid var(--ink); border-bottom: .25mm solid var(--border); }
.stat > b { font-family: var(--serif); font-weight: 400; font-size: 38pt; line-height: 1; color: var(--moss); }
.stat p { font-size: 9.6pt; line-height: 1.45; }
.stat small { display:block; font-size: 6.8pt; color: var(--muted); margin-top: 1.4mm; line-height: 1.35; }
.cards { display:grid; grid-template-columns: 1fr 1fr; gap: 3.6mm; margin-top: 5mm; }
.card { border: .25mm solid var(--border); border-radius: 2.6mm; padding: 3.6mm 3.8mm; }
.card.full { grid-column: 1 / -1; }
.card .q { display:flex; align-items:center; gap: 1.6mm; font-size: 6.8pt; font-weight: 700; letter-spacing: 1.1pt; text-transform: uppercase; color: var(--moss); }
.card .q .ic { width: 3.6mm; height: 3.6mm; }
.card h3 { font-size: 10.2pt; font-weight: 600; margin: 1.4mm 0 2mm; line-height: 1.25; }
.card .msg { background: var(--green-soft); border-radius: 2mm; padding: 2.6mm 3mm; font-size: 8.3pt; line-height: 1.45; }
.card .msg + .msg { margin-top: 1.6mm; }
.card p.n { font-size: 7.6pt; color: var(--ink-2); line-height: 1.4; margin-top: 1.8mm; }
.card ol, .card ul { font-size: 8.3pt; line-height: 1.5; padding-left: 4.2mm; }
.card li + li { margin-top: .6mm; }
.cols2 { columns: 2; column-gap: 6mm; }
.fontes { position:absolute; left: 18mm; right: 18mm; bottom: 15.5mm; font-size: 6.2pt; color: var(--muted); line-height: 1.35; }
"""

def card(icone, quando, titulo, corpo, full=False, nota=""):
    n = f'<p class="n">{nota}</p>' if nota else ""
    return f'<div class="card{" full" if full else ""}"><div class="q">{ic(icone)}{quando}</div><h3>{titulo}</h3>{corpo}{n}</div>'

def msg(*ts):
    return "".join(f'<div class="msg">{t}</div>' for t in ts)

def ol(*its):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in its) + "</ol>"

def ul(*its):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in its) + "</ul>"

def kit(icone, tag, titulo, sub, numero, texto, fonte_num, cards, fontes):
    return f'''<section class="page">{top(icone, tag)}
  <h2>{titulo}</h2>
  <p class="sub">{sub}</p>
  <div class="stat"><b>{numero}</b><p>{texto}<small>{fonte_num}</small></p></div>
  <div class="cards">{"".join(cards)}</div>
  <div class="fontes">{fontes}</div>
  {foot(tag.split(" · ")[1], 0)}
</section>'''

K_TEMPO = kit("clock", "01 · Tempo · Na prática", "A consulta que cabe na hora",
  "O que chega pronto antes da consulta é tempo que você não gasta digitando durante.",
  "24%", "menos faltas com um único lembrete por WhatsApp na véspera, num levantamento de 475 mil consultas.",
  "Preprint medRxiv, 2026, Buenos Aires. Dado preliminar.",
  [card("calendar-check", "2 dias antes", "Confirmação com questionário",
        msg("Oi, [nome], tudo bem? Confirmando sua consulta de [dia] às [hora]. Para a gente aproveitar melhor o tempo, me responde este questionário rápido até [véspera]: [link]. Se precisar trocar, tenho [opção 1] ou [opção 2]."),
        nota="Já mande duas opções de troca: quem não pode vir remarca em vez de sumir."),
   card("clipboard-pen", "Questionário de pré-consulta", "Seis perguntas, 3 minutos para ela",
        ol("O que mudou desde a última consulta?", "O que foi mais fácil de seguir?", "O que não coube na sua rotina?",
           "Fez algum exame novo? Pode mandar foto.", "De 0 a 10: sono, intestino e disposição.", "O que você quer resolver nesta consulta?")),
   card("repeat", "Na hora de prescrever", "Plano a partir de modelo",
        ul("Salve 3 modelos que você mais usa (quem come fora, quem acorda cedo, quem trabalha em turno).",
           "Parta do modelo e ajuste só o que mudou desde a última consulta.",
           "Entregue junto uma lista de substituição por grupo: ela troca sem precisar te chamar."),
        nota="Os vídeos de plano com mais views falam de velocidade, não de técnica: a dor é o tempo de digitar."),
   card("message-square-text", "Mensagem automática do WhatsApp", "Duas janelas por dia",
        msg("Oi, obrigada pela mensagem. Eu respondo todas às 13h e às 17h30. Se for algo urgente sobre o seu plano, escreva URGENTE no começo."),
        nota="Ative como resposta automática do WhatsApp Business."),
   card("notebook-pen", "10 minutos depois de cada consulta", "Ficha fechada antes da próxima paciente",
        '<div class="cols2">' + ol("O que ela contou, com as palavras dela", "O que mudou (peso, exame, sintoma)", "O que combinamos",
           "O que checar no próximo retorno", "O que ficou pendente comigo") + "</div>", full=True)],
  "Fontes: lembretes reduzem faltas em 61 estudos (BMC Health Serv Res, 2023); WhatsApp ~24 h antes, risco relativo 0,76 (medRxiv, 2026). Dicas mais vistas e comentadas no YouTube por nutricionistas em 17/11/2026: pesquisa Cauly.")

K_RET = kit("heart-handshake", "02 · Retenção · Na prática", "Seis mensagens que seguram a paciente",
  "Uma para cada momento em que ela costuma sumir. Copie, troque o que está entre colchetes e mande.",
  "17,7%", "dos pacientes chegaram ao 2º retorno num ambulatório de nutrição clínica com 872 pacientes (67,4% foram ao 1º).",
  "Estudo brasileiro em ambulatório universitário (Dialnet). Um estudo, não a média do país.",
  [card("calendar-clock", "Antes de ela sair", "Retorno marcado na consulta",
        msg("Combinado então: nosso próximo encontro é [dia] às [hora]. É nele que a gente ajusta o que não coube na sua rotina."),
        nota="A dica mais validada nos comentários: a adesão subiu quando a nutri passou a marcar o retorno antes de a paciente sair."),
   card("file-text", "Dia seguinte", "Resumo do combinado",
        msg("[Nome], o resumo do que combinamos: 1) [meta 1] 2) [meta 2] 3) [meta 3]. Se algo não couber na semana, me conta que a gente ajusta antes do retorno.")),
   card("message-circle", "Dia 7", "Check-in da semana",
        msg("Oi, [nome]. Uma semana de plano: o que está sendo mais fácil e o que está pesando?")),
   card("target", "Véspera do retorno", "Lembrete com o compromisso dela",
        msg("Oi, [nome]. Amanhã às [hora] é o nosso retorno. Você se comprometeu a [meta dela]; traz como foi para a gente olhar junto."),
        nota="Lembrete que cita o compromisso reduziu faltas de 21,1% para 14,2% num teste de mensagens de um serviço de saúde."),
   card("refresh-ccw", "Quando ela começa a sumir", "Mensagem pessoal",
        msg("Oi, [nome], lembrei de você porque falamos de [algo que ela contou]. Como estão as coisas? Se a rotina apertou, a gente simplifica o plano para essa fase."),
        nota="Sinais: parou de mandar foto, remarcou duas vezes, só responde “tudo certo”."),
   card("calendar-check", "Retorno vencido", "Remarcar sem culpa",
        msg("Oi, [nome]. Seu retorno ficou para trás, e tudo bem. Tenho [opção 1] ou [opção 2] esta semana. Qual fica melhor para você?"))],
  "Fontes: Dialnet (adesão ao retorno, ambulatório universitário); UFRN (61% não voltaram após a 1ª consulta, pacientes de risco cardiovascular); Clalit Health Services, teste A/B de mensagens (PMC7310733); mensagens entre consultas: −2,28 kg a mais que o controle em 12 ensaios (Skinner, Obesity Reviews, 2020).")

K_AT = kit("stethoscope", "03 · Atendimento · Na prática", "Perguntas que fazem ela se sentir lembrada",
  "O plano só funciona se ela sair lembrando dele. Estas frases cabem em qualquer consulta.",
  "até 80%", "do que é dito numa consulta é esquecido logo depois, e quase metade do que fica é lembrado errado.",
  "Kessels, 2003, citado pela AHRQ (agência de qualidade em saúde dos EUA).",
  [card("messages-square", "Abertura do retorno", "Três perguntas para começar",
        ol("Da última vez você me contou que [frase dela]. Como ficou isso?", "De 0 a 10, quanto o plano coube na sua semana?",
           "Se a gente mudasse uma coisa só hoje, qual seria?")),
   card("user-round-check", "Durante", "Escuta sem tela",
        ul("Leia a ficha dela 5 minutos antes de chamar.", "Na consulta, anote só as frases dela.", "Olhe para ela, não para o computador."),
        nota="“Esqueça o computador. Foque 100% da sua atenção no paciente enquanto ele fala.” Annie Bello, vídeo com 65 mil views."),
   card("repeat", "Antes de encerrar", "A pergunta de checagem",
        msg("Para eu ter certeza de que expliquei bem: como você vai fazer no almoço do trabalho a partir de amanhã?"),
        nota="Quando a paciente repete o plano com as palavras dela, a lembrança subiu de 69% para 82% (EM-TeBa, 2020)."),
   card("flag", "Plano “se... então”", "Ela escreve, você só ajusta",
        msg("Se eu chegar com fome depois das 19h, então como o lanche que deixei pronto.",
            "Se esquecer a marmita, então peço prato feito: arroz, feijão, proteína e salada."),
        nota="Planos simples e específicos funcionam melhor que planos complexos (meta-análise com 70 intervenções)."),
   card("list-checks", "Fechamento em três linhas", "O que ela leva para casa", ol("O que muda a partir de amanhã (uma coisa só).", "O que ela vai observar até o retorno.", "A data do próximo encontro, já marcada."), full=True)],
  "Fontes: AHRQ, Teach-Back; EM-TeBa (Int J Emerg Med, 2020); Carrero et al., 2019 (planos “se... então”, 70 intervenções); Adriaanse et al., 2011; vídeos de consulta mais vistos no YouTube (pesquisa Cauly, 17/11/2026).")

K_CONT = kit("camera", "04 · Conteúdo · Na prática", "O que muda no Instagram em 2027",
  "O novo Código de Ética dos nutricionistas tem data para valer. Vale ajustar o perfil antes.",
  "23/01", "de 2027 é quando entra em vigor o novo Código de Ética e de Conduta (Resolução CFN 856/2026), com regras sobre divulgação de resultados, conflito de interesse e inteligência artificial.",
  "Vigência adiada pela Resolução CFN 858/2026. Confira o texto oficial em cfn.org.br.",
  [card("message-circle-off", "Não poste", "O que já é vedado",
        ul("Fotos de antes e depois de paciente.", "Promessa de resultado (“perca 5 kg em 30 dias”).", "Dados ou imagem de quem você atende sem autorização."),
        nota="A vedação ao antes e depois já existe no código atual, segundo o CFN."),
   card("sparkles", "Novo", "O que pede mais cuidado",
        ul("Parceria ou marca: declarar de forma clara em todo post.", "Conteúdo feito com IA: o novo código dedica uma seção a isso.", "Ambiente virtual vale como consultório para as regras."),
        nota="Resumo da imprensa e de portais de nutrição; o texto oficial manda."),
   card("list-checks", "Antes de publicar", "Cinco perguntas",
        ol("Ensina algo que ela pode usar hoje?", "Identifica alguma paciente?", "Promete resultado?", "Tem marca? Está declarada?", "Usou IA? Está claro?")),
   card("video", "Uma tarde por semana", "Produção em lote",
        ol("Anote as perguntas que as pacientes repetem na semana.", "Escolha três.", "Grave as três em sequência.", "Edite e agende tudo de uma vez."),
        nota="Carrossel para quem salva (maior engajamento por post); Reels para chegar em quem não te segue."),
   card("lightbulb", "Seis pautas que continuam permitidas", "Tiradas do próprio consultório",
        '<div class="cols2">' + ul("O que eu pergunto antes de montar o seu plano", "Por que eu peço seus exames antigos",
           "O que acontece entre uma consulta e outra", "Como ler um rótulo em 10 segundos",
           "O que fazer quando a semana sai do plano", "A dúvida da semana no consultório") + "</div>", full=True)],
  "Fontes: CFN, Código de Ética e de Conduta do Nutricionista; Resoluções CFN 856/2026 e 858/2026; Exame e Metrópoles (2026); Socialinsider, benchmarks Instagram 2026 (carrossel 0,55% x Reels 0,52% de engajamento).")

CSS = CSS + CSS_KIT
# ordem: capa, tempo, kit, retenção, kit, atendimento, kit, conteúdo, kit, final
P = [P[0], P[1], K_TEMPO, P[2], K_RET, P[3], K_AT, P[4], K_CONT, P[5]]
_n = [0]
def _pg(m):
    _n[0] += 1
    return m.group(0)
TOT = len(P)
P = [re.sub(r"\d\d / 06|00 / 06", f"{i+1:02d} / {TOT:02d}", p) for i, p in enumerate(P)]

html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Quatro dores do consultório · Cauly</title>
<link rel="stylesheet" href="../../brand/tokens.css"><style>{CSS}</style></head><body>{"".join(P)}</body></html>'''
(AQUI / "index.html").write_text(html)
print("ok")
