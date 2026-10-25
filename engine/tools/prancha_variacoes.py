import json, sys
from playwright.sync_api import sync_playwright
B = {
 "modelo-1": ("Modelo 1 · Foto com legenda", "A cena continua sendo o centro. Muda como a foto conta a cena.", [
   ("base-1-foto-legenda/slide-02.png", "Base", "Legenda", "Uma foto, uma cena. Continua sendo o slide mais usado."),
   ("m1/slide-01.png", "1.2", "Sequência", "Três quadros da mesma cena, em ordem de tempo. Para mostrar que o dia se arrasta."),
   ("m1/slide-02.png", "1.3", "Detalhe marcado", "Círculo à mão em volta do que importa na foto. Para apontar o detalhe que passa batido."),
   ("m1/slide-03.png", "1.4", "Linha do dia", "Diagrama simples sobre a foto escurecida. Leva a etiqueta Exemplo quando as horas são ilustrativas."),
 ]),
 "modelo-2": ("Modelo 2 · Duas fotos", "Pares e grupos de cenas, sempre com a legenda amarela e o corte branco.", [
   ("base-2-duas-fotos/slide-02.png", "Base", "Em cima e embaixo", "Antes e depois, causa e efeito."),
   ("m2/slide-01.png", "2.2", "Lado a lado", "Duas fotos verticais. Para dois momentos do mesmo gesto."),
   ("m2/slide-02.png", "2.3", "Quatro quadros", "Quatro fotos com um só tratamento de cor. Para mostrar que algo está espalhado."),
   ("m2/slide-03.png", "2.4", "Mosaico", "Uma foto grande e duas pequenas. Para o plano e o que aconteceu com ele."),
 ]),
 "modelo-6": ("Modelo 6 · Manchete com foto", "Dado com fonte. Muda a forma de provar, nunca a regra da fonte na tela.", [
   ("base-6-manchete-foto/slide-04.png", "Base", "Número", "Número grande, frase e fonte."),
   ("m6/slide-01.png", "6.2", "Recorte", "Print do artigo ou da notícia colado no papel. A versão final usa o print real da página."),
   ("m6/slide-02.png", "6.3", "Régua", "Diagrama de faixa. Cada valor da régua tem fonte."),
   ("m6/slide-03.png", "6.4", "Meia página", "Foto encostada no topo e o número no branco."),
   ("m6/slide-04.png", "6.5", "Objeto 3D", "Objeto feito em código, sem texto encostando nele."),
 ]),
 "post-unico": ("Post único", "Uma imagem só. Rodapé com o logo e o @, sem seta. Frase principal com até 8 palavras.", [
   ("unico-1-frase/slide-01.png", "P1", "Frase sobre foto", "Para frases de marca e manifesto curto."),
   ("unico-2-objeto/slide-01.png", "P2", "Objeto", "Objeto em 3D ou de papel, com pergunta. Pede comentário."),
   ("unico-3-recorte/slide-01.png", "P3", "Recorte comentado", "Print de artigo ou notícia com a leitura da Cauly em uma frase."),
   ("unico-4-calendario/slide-01.png", "P4", "Calendário", "Mês em grade com o dia marcado à mão. Para datas e prazos da rotina."),
 ]),
}
css = """<meta charset="utf-8"><link rel="stylesheet" href="../../../brand/tokens.css"><style>
body{margin:0;background:var(--surface);font-family:var(--sans);color:var(--ink)} .w{padding:80px 80px 90px}
h1{font-family:var(--serif);font-weight:400;font-size:76px;margin:0 0 14px;letter-spacing:-.01em} .lead{font-size:28px;color:var(--muted);margin:0 0 60px}
.row{display:flex;gap:36px} .c{width:430px} .c img{width:430px;height:537px;display:block;box-shadow:0 10px 30px rgba(0,0,0,.12)}
.k{margin-top:26px;font:600 19px var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--moss)} .n{font:700 30px var(--sans);margin-top:6px}
.d{font:500 22px/1.4 var(--sans);color:var(--ink-2);margin-top:10px}</style>"""
with sync_playwright() as pw:
  b = pw.chromium.launch(); p = b.new_page(viewport={"width": 100, "height": 100})
  for nome, (tt, lead, cards) in B.items():
    h = css + f'<div class="w" id="w"><h1>{tt}</h1><p class="lead">{lead}</p><div class="row">' + "".join(
      f'<div class="c"><img src="../{f}"><div class="k">{k}</div><div class="n">{n}</div><div class="d">{d}</div></div>' for f, k, n, d in cards) + "</div></div>"
    open(f"out/variacoes/pranchas/{nome}.html", "w").write(h)
    W = 160 + len(cards) * 430 + (len(cards) - 1) * 36
    p.set_viewport_size({"width": W, "height": 1000}); p.goto(f"http://127.0.0.1:{sys.argv[1]}/out/variacoes/pranchas/{nome}.html"); p.wait_for_timeout(500)
    p.locator("#w").screenshot(path=f"out/variacoes/pranchas/{nome}.png")
  b.close()
