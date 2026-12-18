# -*- coding: utf-8 -*-
"""Disegna immagini/bruciatura.png: il bordo bruciato che si sovrappone al testo del foglio D6.
Trasparente dove la carta e' rimasta, bianco dove non c'e' piu'. Serve numpy, scipy e pillow."""
import os
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image

L, A = 1680, 1260
rnd = np.random.default_rng(1951)

def rumore(passo):
    r = gaussian_filter(rnd.standard_normal((A, L)), passo, mode="reflect")
    return r / np.abs(r).max()

y, x = np.mgrid[0:A, 0:L].astype(float)
# il fuoco e' entrato da destra e da sotto; in alto e a sinistra la carta e' integra.
# la diagonale passa sopra il sole della firma, che resta a meta'
dist = np.minimum.reduce([(L - 190) - x + .10 * y, (A - 215) - y + .05 * x, (2325 - (x + y * 1.15)) * .66])
dist += 75 * rumore(60) + 34 * rumore(20) + 12 * rumore(6) + 4 * rumore(2)

rgb = np.zeros((A, L, 3)); alfa = np.zeros((A, L))
def strato(da, a, colore_da, colore_a, alfa_da, alfa_a):
    m = (dist >= da) & (dist < a)
    t = np.clip((dist - da) / (a - da), 0, 1)
    for c in range(3):
        rgb[..., c][m] = (colore_da[c] + (colore_a[c] - colore_da[c]) * t)[m]
    alfa[m] = (alfa_da + (alfa_a - alfa_da) * t)[m]
strato(-9e9, 0, (255, 255, 255), (255, 255, 255), 1, 1)
strato(0, 16, (24, 20, 18), (30, 20, 14), 1, 1)                 # carbone
strato(16, 44, (30, 20, 14), (84, 46, 18), 1, .78)              # marrone scuro
strato(44, 90, (84, 46, 18), (170, 112, 52), .70, .20)          # tostato
strato(90, 170, (170, 112, 52), (214, 178, 120), .20, 0)        # alone
macchie = np.clip(rumore(45), 0, 1) * .08                        # fumo sulla carta
m = dist >= 60
alfa[m] = np.maximum(alfa[m], macchie[m]); buio = m & (macchie >= alfa)
rgb[buio] = (120, 92, 60)
# bordi integri: taglio dritto, con un filo d'ombra
fuori = (x < 28 + .004 * y) | (y < 34 + .006 * x)
filo = ~fuori & ((x < 31 + .004 * y) | (y < 37 + .006 * x)) & (dist > 0)
rgb[fuori] = 255; alfa[fuori] = 1
rgb[filo] = (150, 140, 120); alfa[filo] = .8
out = np.dstack([rgb, alfa * 255]).clip(0, 255).astype(np.uint8)
dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), "immagini", "bruciatura.png")
Image.fromarray(out, "RGBA").save(dst, optimize=True)
print(dst, os.path.getsize(dst))
