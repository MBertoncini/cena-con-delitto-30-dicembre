# -*- coding: utf-8 -*-
"""Rende le foto di scena meno «da catalogo»: luce meno uniforme, grana, colori un po' spenti.
Parte sempre dagli originali del commit 74975ef, quindi si puo' rilanciare. Serve git, numpy, scipy e pillow."""
import io, os, subprocess
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image

QUI = os.path.dirname(os.path.abspath(__file__))
FOTO = ["scale", "nicchia", "camera", "telefono", "ciabatta", "latta", "chiavi", "vaschetta"]
rnd = np.random.default_rng(1230)

for nome in FOTO:
    dati = subprocess.run(["git", "show", f"74975ef:./immagini/{nome}.jpg"], cwd=QUI, capture_output=True, check=True).stdout
    im = Image.open(io.BytesIO(dati)).convert("RGB")
    if nome == "telefono":          # si taglia via il coperchio con le cerniere: nella storia il coperchio e' staccato
        im = im.crop((0, 148, im.width, im.height - 20))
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
    Image.fromarray(a).save(os.path.join(QUI, "immagini", nome + ".jpg"), quality=86)
    print(nome, w, h)
