# Guia das 4 dores, versão PDF interativa (v9: grifo verde arredondado, sem fundos pretos, sumário de artigo)

```
python3 gerar_pdf.py                         # monta guia.html
NODE_PATH=$(npm root -g) node render.js tmp.pdf   # A4 + campos.json com a posição dos campos
python3 campos.py tmp.pdf guia-4-dores.pdf   # campos preenchíveis e caixas de marcar (PyMuPDF)
```
Índice clicável, botões "Abrir no WhatsApp" (wa.me), campos nas páginas 3, 7 e 8, link para a versão web.
Ícones Lucide 0.460 em ../icones. Gráficos só com números que têm fonte (rodapé de cada página).
Foto da capa: Pexels 24837736 (Hazily Light), https://www.pexels.com/photo/chair-in-empty-room-24837736/, em preto e branco. Acervo foto/pexels/24837736-2400.jpg.
