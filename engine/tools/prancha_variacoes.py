"""Pranchas das variações dos modelos 1, 2 e 6 (docs/carrossel-variacoes.md).

  for m in 1 2 6; do python engine/render.py slides templates/carrossel-editorial --data briefs/variacoes/$m-variacoes.json --outdir out/variacoes/$m-variacoes; done
  for m in 1-foto-legenda 2-duas-fotos 6-manchete-foto; do python engine/render.py slides templates/carrossel-editorial --data briefs/modelos/$m.json --outdir out/variacoes/base-$m; done
  python -m http.server 8765 --bind 127.0.0.1 &   # na raiz do repo
  python engine/tools/prancha_variacoes.py 8765    # → out/variacoes/pranchas/modelo-{1,2,6}.png
"""
import json, sys
from playwright.sync_api import sync_playwright
B = {
 "modelo-1": ("Modelo 1 · Foto com legenda", "A cena continua no centro, com legenda branca no topo à esquerda e embaixo à direita. Muda como a foto conta a cena.", [
   ("base-1-foto-legenda/slide-02.png", "Base", "Legenda", "Uma foto, uma cena. Espinha do carrossel."),
   ("1-variacoes/slide-01.png", "1.2 · sequencia", "Sequência", "Três quadros da mesma cena, em ordem de tempo."),
   ("1-variacoes/slide-02.png", "1.3 · anotacao", "Detalhe marcado", "Círculo à mão no detalhe que passa batido."),
   ("1-variacoes/slide-03.png", "1.4 · linha", "Linha do dia", "Diagrama de horas sobre a foto. Leva Exemplo quando é ilustrativo."),
   ("1-variacoes/slide-04.png", "1.5 · moldura", "Moldura", "Foto impressa e emoldurada. Para memória e relação com a paciente."),
   ("1-variacoes/slide-05.png", "1.6 · lista", "Lista riscada", "Tarefas da rotina, feitas e pendentes, sobre a foto."),
 ]),
 "modelo-2": ("Modelo 2 · Duas fotos", "Pares e grupos de cenas, sempre com legenda amarela e corte branco de 6 px.", [
   ("base-2-duas-fotos/slide-02.png", "Base", "Em cima e embaixo", "Antes e depois, causa e efeito."),
   ("2-variacoes/slide-01.png", "2.2 · lado", "Lado a lado", "Dois momentos do mesmo gesto."),
   ("2-variacoes/slide-02.png", "2.3 · quatro", "Quatro quadros", "Algo espalhado em quatro lugares."),
   ("2-variacoes/slide-03.png", "2.4 · mosaico", "Mosaico", "O plano e o que aconteceu com ele."),
   ("2-variacoes/slide-04.png", "2.5 · detalhe", "Plano e detalhe", "A mesma imagem aberta e ampliada, com o quadro marcado."),
   ("2-variacoes/slide-05.png", "2.6 · tres", "Três tempos", "Três horas do mesmo dia, em colunas."),
 ]),
 "modelo-6": ("Modelo 6 · Manchete com foto", "Um slide, uma prova. Título até 8 palavras, no máximo 3 camadas de leitura, fonte sempre na tela.", [
   ("base-6-manchete-foto/slide-04.png", "Base", "Número", "Um número, uma frase, a fonte."),
   ("6-variacoes/slide-01.png", "6.2 · recorte", "Recorte", "Título e print. Sem apoio: o print fala sozinho."),
   ("6-variacoes/slide-02.png", "6.3 · regua", "Régua", "Título e régua com 2 marcos. Sem apoio."),
   ("6-variacoes/slide-03.png", "6.4 · meia", "Meia página", "Foto, número e frase de até 12 palavras."),
   ("6-variacoes/slide-04.png", "6.5 · objeto", "Objeto 3D", "Título e objeto. Para datas e documentos."),
   ("6-variacoes/slide-05.png", "6.6 · barras", "Gráfico de barras", "3 a 4 valores da mesma fonte, unidade no título."),
   ("6-variacoes/slide-06.png", "6.7 · fluxo", "Linha do tempo", "3 etapas de até 8 palavras."),
   ("6-variacoes/slide-07.png", "6.8 · noticia", "Notícia com foto", "Foto, print e uma frase. Sem título."),
 ]),
}
css = """<meta charset="utf-8"><link rel="stylesheet" href="../../../brand/tokens.css"><style>
body{margin:0;background:var(--surface);font-family:var(--sans);color:var(--ink)} .w{padding:80px 80px 90px}
h1{font-family:var(--serif);font-weight:400;font-size:76px;margin:0 0 14px;letter-spacing:-.01em} .lead{font-size:28px;color:var(--muted);margin:0 0 60px}
.row{display:grid;grid-template-columns:repeat(4,430px);gap:56px 36px} .c{width:430px} .c img{width:430px;height:537px;display:block;box-shadow:0 10px 30px rgba(0,0,0,.12)}
.k{margin-top:26px;font:600 19px var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--moss)} .n{font:700 30px var(--sans);margin-top:6px}
.d{font:500 22px/1.4 var(--sans);color:var(--ink-2);margin-top:10px}</style>"""
with sync_playwright() as pw:
  b = pw.chromium.launch(); p = b.new_page(viewport={"width": 100, "height": 100})
  for nome, (tt, lead, cards) in B.items():
    h = css + f'<div class="w" id="w"><h1>{tt}</h1><p class="lead">{lead}</p><div class="row">' + "".join(
      f'<div class="c"><img src="../{f}"><div class="k">{k}</div><div class="n">{n}</div><div class="d">{d}</div></div>' for f, k, n, d in cards) + "</div></div>"
    open(f"out/variacoes/pranchas/{nome}.html", "w").write(h)
    W = 160 + 4 * 430 + 3 * 36
    p.set_viewport_size({"width": W, "height": 1000}); p.goto(f"http://127.0.0.1:{sys.argv[1]}/out/variacoes/pranchas/{nome}.html"); p.wait_for_timeout(500)
    p.locator("#w").screenshot(path=f"out/variacoes/pranchas/{nome}.png")
  b.close()
