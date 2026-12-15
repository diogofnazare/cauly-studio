"""Gera fotos-placeholder (desfoques suaves) para testar layouts sem banco de imagens.
Troque pelos arquivos reais em assets/fotos/ antes de publicar."""
import sys, numpy as np
from PIL import Image, ImageFilter
from pathlib import Path
out = Path(sys.argv[1] if len(sys.argv) > 1 else "assets/fotos"); out.mkdir(parents=True, exist_ok=True)
pal = [[(232,226,214),(196,182,160),(120,138,112),(70,84,70)],
       [(240,236,230),(210,200,186),(160,150,138),(88,80,72)],
       [(226,232,224),(170,190,170),(96,120,100),(45,60,50)],
       [(236,228,220),(214,190,170),(150,120,100),(60,50,44)]]
rng = np.random.default_rng(7)
for i, cols in enumerate(pal):
    W, H = 1600, 2000
    img = np.zeros((H, W, 3), float) + cols[0]
    yy, xx = np.mgrid[0:H, 0:W]
    for k in range(9):
        c = np.array(cols[rng.integers(1, 4)]); cx, cy = rng.uniform(0, W), rng.uniform(0, H); r = rng.uniform(250, 800)
        m = np.exp(-(((xx-cx)**2 + (yy-cy)**2) / (2*r*r)))[..., None] * rng.uniform(.4, .9)
        img = img*(1-m) + c*m
    im = Image.fromarray(np.clip(img, 0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(30))
    n = (rng.normal(0, 6, (H, W, 1))).repeat(3, 2)
    im = Image.fromarray(np.clip(np.asarray(im, float) + n, 0, 255).astype("uint8"))
    im.save(out / f"exemplo-{i+1:02d}.jpg", quality=88); print(out / f"exemplo-{i+1:02d}.jpg")
