# -*- coding: utf-8 -*-
"""Rende le foto di scena meno «da catalogo»: luce meno uniforme, grana, colori un po' spenti.
Parte sempre dagli originali del commit 74975ef, quindi si puo' rilanciare. Serve git, numpy, scipy e pillow."""
import io, os, subprocess, sys
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image, ImageDraw

QUI = os.path.dirname(os.path.abspath(__file__))
FOTO = ["scale", "nicchia", "camera", "telefono", "ciabatta", "latta", "chiavi", "vaschetta"]
rnd = np.random.default_rng(1230)

def sole(im):
    """Busta verde: al posto del sole della foto, lo stesso sole a otto raggi di stampe.SUN."""
    x0, y0, x1, y1 = 914, 415, 994, 493                           # riquadro del sole nella foto gia' tagliata
    a = np.asarray(im).astype(float)
    pezzo = a[y0:y1, x0:x1]
    h, w, _ = pezzo.shape
    v, u = np.mgrid[0:h, 0:w]
    bordo = np.minimum.reduce([v, u, h - 1 - v, w - 1 - u]) < 6   # sfondo: un piano di colore stimato sul bordo
    A = np.stack([np.ones(bordo.sum()), u[bordo], v[bordo]], 1)
    for c in range(3):
        k = np.linalg.lstsq(A, pezzo[..., c][bordo], rcond=None)[0]
        res = pezzo[..., c] - (k[0] + k[1] * u + k[2] * v)
        pezzo[..., c] = k[0] + k[1] * u + k[2] * v + rnd.standard_normal((h, w)) * max(res[bordo].std() * .8, 1)
    a[y0:y1, x0:x1] = pezzo
    im = Image.fromarray(np.clip(a, 0, 255).astype("uint8"))
    z = 4                                                         # tratto morbido: si disegna in grande e si riduce
    m = Image.new("L", (im.width * z, im.height * z), 0); d = ImageDraw.Draw(m)
    cx, cy, r = 954 * z, 454 * z, 12 * z
    d.ellipse([cx - r, cy - r * .9, cx + r, cy + r * .9], outline=215, width=int(2.4 * z))
    for n in range(8):
        t = n * np.pi / 4; s, c = np.sin(t), np.cos(t)
        d.line([cx + c * r * 1.6, cy + s * r * 1.45, cx + c * r * 2.45, cy + s * r * 2.2], fill=215, width=int(2.4 * z))
    m = m.resize(im.size, Image.LANCZOS)
    im.paste(Image.new("RGB", im.size, (24, 46, 34)), (0, 0), m)
    return im

for nome in FOTO:
    dati = subprocess.run(["git", "show", f"74975ef:./immagini/{nome}.jpg"], cwd=QUI, capture_output=True, check=True).stdout
    im = Image.open(io.BytesIO(dati)).convert("RGB")
    if nome == "telefono":          # si taglia via il coperchio con le cerniere: nella storia il coperchio e' staccato
        im = sole(im.crop((0, 148, im.width, im.height - 20)))
    a = np.asarray(im).astype(float)
    h, w, _ = a.shape
    y, x = np.mgrid[0:h, 0:w]
    cx, cy = w * rnd.uniform(.38, .62), h * rnd.uniform(.38, .6)
    d = np.hypot((x - cx) / w, (y - cy) / h)
    luce = 1.05 - .42 * np.clip(d - .12, 0, None)                 # flash del telefono: centro chiaro, bordi scuri
    grigio = a.mean(axis=2, keepdims=True)
    a = (grigio + (a - grigio) * .86) * luce[..., None] * np.array([1.02, 1.0, .95])
    grana = gaussian_filter(rnd.standard_normal((h, w)), .7) * 9 + gaussian_filter(rnd.standard_normal((h, w)), 2) * 8
    a = np.clip(a + grana[..., None], 0, 255).astype("uint8")
    if len(sys.argv) > 1 and nome not in sys.argv[1:]:            # python ritocco_foto.py telefono: salva solo quella
        continue
    Image.fromarray(a).save(os.path.join(QUI, "immagini", nome + ".jpg"), quality=86)
    print(nome, w, h)
