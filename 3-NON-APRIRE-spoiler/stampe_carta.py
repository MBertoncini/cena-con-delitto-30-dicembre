# -*- coding: utf-8 -*-
"""
Versione interamente su carta (senza app).
Genera stampe_carta.html -> ../2-DA-CONDIVIDERE/stampe-VERSIONE-CARTA-NON-LEGGERE.pdf
Due passaggi: il primo misura quante pagine occupa ogni pacchetto, il secondo aggiunge
fogli di riempimento perché i pacchetti dello stesso tipo abbiano tutti lo stesso numero di fogli.
"""
import html as H, json, os, random, re, subprocess
import contenuto as C
import stampe
from genera import md, EDGE, HERE, OUT

CARTA_HTML = os.path.join(HERE, "stampe_carta.html")
CARTA_PDF = os.path.join(OUT, "stampe-VERSIONE-CARTA-NON-LEGGERE.pdf")
LETTERE = ["A", "B", "C", "D", "E", "F"]

CSS_CARTA = r"""
@page { size: A4; margin: 12mm 13mm; }
@page full { size: A4; margin: 0; }
.page { page: full; }
.pkt { position: relative; break-before: page; page-break-before: always; font-size: 10.4pt; line-height: 1.42; }
.pkt .lab { height: 87mm; margin: 0 -13mm; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;
  background-color: #f3f3f3; background-image: repeating-linear-gradient(45deg, rgba(0,0,0,.10) 0 2px, transparent 2px 7px), repeating-linear-gradient(-45deg, rgba(0,0,0,.08) 0 2px, transparent 2px 9px);
  border-bottom: .35mm dashed #999; box-sizing: border-box; }
.pkt .lab .inner { background: #fff; border: 2.5mm solid #111; padding: 5mm 9mm; max-width: 170mm; }
.pkt .lab .k { font-size: 10.5pt; letter-spacing: .3em; text-transform: uppercase; color: #8a1020; font-weight: 700; }
.pkt .lab .t { font-family: Georgia, serif; font-size: 30pt; font-weight: 800; line-height: 1.05; margin: 2mm 0; }
.pkt .lab .s { font-size: 12.5pt; font-weight: 600; }
.pkt .lab .n { font-size: 9pt; color: #555; margin-top: 2mm; }
.pkt .f2 { position: absolute; left: -13mm; width: 210mm; top: 186mm; border-top: .35mm dashed #999; }
.pkt .mk { color: #fff; font-size: 1pt; }
.pkt .stop2 { font-size: 7.5pt; color: #a00; text-transform: uppercase; letter-spacing: .2em; text-align: center; margin: 3mm 0 2mm; }
.pkt h2 { font-family: Georgia, serif; font-size: 15pt; margin: 3mm 0 2mm; }
.pkt h3 { font-size: 11.5pt; margin: 3.5mm 0 1mm; color: #6a0f1c; break-after: avoid; }
.pkt p { margin: 1.4mm 0; }
.pkt ul, .pkt ol { margin: 1mm 0; padding-left: 5mm; }
.pkt li { margin: .8mm 0; }
.pkt blockquote { margin: 2mm 0; padding: 1.5mm 4mm; border-left: 1mm solid #c9862e; font-style: italic; background: #fbf5ea; }
.pkt .box { border: .3mm solid #4a9; background: #f1faf5; padding: 2mm 3.5mm; margin: 2mm 0; break-inside: avoid; }
.pkt .box.warn { border-color: #c33; background: #fdf0f0; }
.pkt .box.gold { border-color: #c9862e; background: #fdf7ec; }
.pkt .phone { font-family: Consolas, monospace; font-size: 9pt; border: .3mm solid #888; border-radius: 2mm; padding: 2mm 3mm; margin: 2mm 0; background: #f6f6f6; break-inside: avoid; }
.pkt .big { font-family: Georgia, serif; font-size: 20pt; font-weight: 800; text-align: center; margin: 3mm 0; }
.pkt .mappa svg { width: 100%; max-width: 115mm; display: block; margin: 2mm auto; color: #111; }
.pkt .filler { break-before: page; page-break-before: always; text-align: center; color: #999; padding-top: 110mm; font-size: 10pt; }
.pkt .badge2 { width: 110mm; height: 45mm; margin: 5mm auto 0; display: flex; flex-direction: column; align-items: center; justify-content: center; border: .5mm dashed #555; border-radius: 4mm; break-inside: avoid; }
.pkt .badge2 .hi { font-size: 11pt; letter-spacing: .25em; text-transform: uppercase; color: #8a1020; }
.pkt .badge2 .nm { font-family: Georgia, serif; font-size: 36pt; font-weight: 800; }
.pkt .slip2 { width: 120mm; margin: 4mm auto 0; border: .4mm dashed #555; padding: 3mm 4mm; font-size: 9pt; break-inside: avoid; }
.pkt .crime { position: static; margin-top: 5mm; height: 70mm; break-inside: avoid; }
.pkt .letter-box { border: 1mm solid #111; text-align: center; padding: 3mm; margin: 2mm 0 3mm; }
.pkt .letter-box .v { font-family: Georgia, serif; font-size: 34pt; font-weight: 800; }
.free2 { break-before: page; }
"""

def e(s):
    return H.escape(s, quote=False)

def pkt(pid, kicker, title, sub, note, body, filler=0):
    fill = "".join('<div class="filler">Foglio di riempimento.<br>Non contiene niente: serve solo a rendere tutti i pacchetti dello stesso tipo uguali da fuori.</div>' for _ in range(filler))
    return (f'<section class="pkt"><div class="lab"><div class="inner"><div class="k">{kicker}</div><div class="t">{title}</div>'
            f'<div class="s">{sub}</div><div class="n">{note}</div></div></div><div class="f2"></div>'
            f'<span class="mk">PKTID-{pid}-END</span><div class="stop2">stop · se stai piegando, non leggere oltre</div>{body}{fill}</section>')

def adatta(htmltxt):
    """Adatta l'HTML dell'app alla carta: widget e riferimenti all'app."""
    htmltxt = re.sub(r'<div data-w="pin"[^>]*></div>',
                     '<div class="box gold"><p><b>Il telefono è nella busta TELEFONO.</b> Chi pensa di avere il PIN lo dice ad alta voce. Un\'altra persona apre la busta e legge <b>solo la prima riga</b>: se il PIN è giusto, legge tutto ad alta voce; se è sbagliato, richiude. Tre errori della stessa persona: due minuti di attesa.</p></div>', htmltxt)
    htmltxt = htmltxt.replace('<div data-w="reveal"></div>', '')
    return htmltxt

def instructions(n_pagine, conteggi):
    cp, ca = conteggi
    return f"""
<section class="page"><div class="free">
<h1>Neve Rossa, versione su carta · istruzioni</h1>
<p class="small">Questa pagina non contiene niente del gioco: puoi leggerla. Le altre no, tranne le ultime due (materiale di gioco). Con questa versione non serve l'app: basta un telefono qualsiasi o un orologio per il timer da 7 minuti.</p>
<ol class="steps">
<li><b>Stampa tutto</b>: A4, solo fronte, scala 100%. Prendi i fogli a faccia in giù e guarda solo le fasce grigie in alto con le etichette.</li>
<li><b>Ogni pacchetto comincia con un foglio con l'etichetta</b>. I fogli che seguono, senza etichetta, appartengono allo stesso pacchetto finché non arriva un'altra etichetta. Tienili insieme nell'ordine in cui escono, etichetta sopra.</li>
<li><b>Piega ogni pacchetto tutto insieme</b> come una lettera: il terzo in basso verso l'alto (stampa all'interno), poi tutto il blocco all'indietro, dietro l'etichetta. Chiudi con un pezzo di nastro.</li>
<li><b>Alcuni fogli sono «di riempimento»</b>: servono a fare in modo che i pacchetti dello stesso tipo abbiano lo stesso spessore. Non toglierli.</li>
</ol>
<h3>Cosa c'è (in ordine di stampa)</h3>
<table class="score" style="font-size:9.5pt">
<tr><th>Etichetta</th><th>Quanti</th><th>Cosa farne</th></tr>
<tr><td>REGOLE</td><td>1 pacchetto</td><td>Non va piegato: si legge a tavola all'inizio. Non contiene spoiler.</td></tr>
<tr><td>PERSONAGGIO</td><td>6 pacchetti identici ({cp} fogli ciascuno)</td><td>Ognuno in una busta identica alle altre, senza scritte. Si mescolano e si pescano all'arrivo.</td></tr>
<tr><td>PROLOGO, ATTO 1, ATTO 2, ATTO 3, TELEFONO, FINALE</td><td>6 pacchetti</td><td>Le buste comuni: le tiene chi organizza e si aprono quando lo dice l'etichetta.</td></tr>
<tr><td>PACCHETTO A … F</td><td>24 pacchetti, 4 per lettera ({ca})</td><td>Fai 6 mazzetti, uno per lettera, con un elastico o una graffetta: dentro ci sono i 4 pacchetti di quella lettera. Sul mazzetto scrivi solo la lettera.</td></tr>
<tr><td>REPERTO O1 … O4</td><td>4 fogli</td><td>Ognuno va attaccato con il nastro, piegato, all'oggetto indicato sull'etichetta.</td></tr>
<tr><td>DOCUMENTO D1 … D6</td><td>6 fogli</td><td>Nel sacchetto degli oggetti. D3 e D4 dentro la scatola di latta.</td></tr>
<tr><td>Materiale di gioco</td><td>2 fogli</td><td>Si possono guardare. Schede di voto da ritagliare; verbale e tabellone restano interi sul tavolo.</td></tr>
</table>
<p class="small" style="margin-top:4mm">Totale: {n_pagine} pagine. Buste necessarie: 6 identiche per i personaggi. Tutto il resto si chiude con il nastro (se vuoi, anche le 6 buste comuni in busta). Se una pagina esce storta, ristampa solo quella senza guardarla.</p>
<p class="small">Come si gioca su carta: chi pesca un personaggio trova nella busta la lettera del proprio mazzetto e lo prende. Ogni pacchetto del mazzetto si apre quando si apre la busta comune corrispondente. I reperti con il foglio attaccato si aprono quando si trova l'oggetto, dall'atto scritto sull'etichetta.</p>
</div></section>"""

def build(fill=None):
    """fill: dict pid->numero fogli di riempimento."""
    fill = fill or {}
    rnd = random.Random(C.CODES["alex"] + "carta")   # assegnazione lettere stabile tra i due passaggi
    letters = dict(zip(C.ORDER_BASE, rnd.sample(LETTERE, 6)))
    order_cards = sorted(C.ORDER_BASE, key=lambda c: rnd.random())
    parts = []
    # regole (pubbliche, non piegate)
    parts.append(pkt("REGOLE", "Neve Rossa · senza spoiler", "REGOLE", "Da leggere a tavola all'inizio", "Questo pacchetto non va piegato",
                     "<h2>Regole</h2>" + md(C.RULES) + "<h2>Scaletta</h2>" + md(C.HOWTO)))
    # personaggi
    for c in order_cards:
        name = C.NAMES[c]; short = name.split()[0]
        slip = ('<div class="slip2">' + stampe.SLIP_ALEX.split('>', 1)[1].rsplit('</div>', 1)[0] + '</div>') if c == "alex" else ""
        body = (f'<div class="pname" style="margin-top:2mm">{e(name)}</div><div class="ptag">«{e(C.TAGLINES[c])}»</div>'
                f'<div class="letter-box"><div class="small">Il tuo mazzetto di pacchetti è quello con la lettera</div><div class="v">{letters[c]}</div>'
                f'<div class="small">Prendilo senza farti notare. Ogni pacchetto si apre quando si apre la busta comune con lo stesso nome.</div></div>'
                + md(C.BASE[c]) +
                f'<div class="badge2"><div class="hi">Ciao, sono</div><div class="nm">{e(short.upper())}</div></div>{slip}')
        parts.append(pkt("CARD-" + c, "Neve Rossa · versione su carta", "PERSONAGGIO", "Pesca un pacchetto a caso. Aprilo in disparte.",
                         "6 pacchetti identici · non aprire prima dell'estrazione", body, fill.get("CARD-" + c, 0)))
    # buste comuni
    crime = ('<div class="crime"><div class="in"><div class="b">SCENA DEL CRIMINE</div><div style="font-size:16pt;font-weight:800">LA CANTINA</div>'
             '<div style="font-size:10pt;margin-top:2mm">Qui, alle 19:40 del 30 dicembre 2026, è stato trovato Ludovico «Ludo» Zanardi.<br>Non toccare niente. I carabinieri arrivano all\'alba.</div></div></div>')
    pub = [
        ("PROLOGO", "Si apre all'APERITIVO", "Quando tutti hanno aperto il proprio personaggio e i nascondigli sono fatti", "<h2>Prologo</h2>" + adatta(md(C.PROLOGO_SHARED)) + "<p class='small'>Ritagliate il cartello qui sotto.</p>" + crime),
        ("ATTO 1", "Si apre quando arriva il PRIMO", "Non prima", "<h2>Atto 1. La cantina</h2>" + adatta(md(C.ATTO1_SHARED))),
        ("ATTO 2", "Si apre quando arriva il SECONDO", "Non prima", "<h2>Atto 2. Dieci anni dopo</h2>" + adatta(md(C.ATTO2_SHARED))),
        ("ATTO 3", "Si apre quando arriva il DOLCE", "Non prima", "<h2>Atto 3. Prima di mezzanotte</h2>" + adatta(md(C.ATTO3_SHARED))),
        ("TELEFONO", "Si apre solo nell'Atto 3", "Quando qualcuno dice ad alta voce un PIN di sei cifre. Chi apre legge solo la prima riga.",
         f'<div class="big">PIN giusto: {C.PIN}</div><p style="text-align:center"><b>Se il PIN detto ad alta voce non è questo, richiudete subito senza leggere oltre.</b></p><p style="text-align:center">Se è giusto, il contenuto è sul foglio successivo.</p><div style="break-before:page"></div><h2>Il telefono di Ludo</h2><p>Chi ha detto il PIN giusto legge ad alta voce.</p>' + md(C.PHONE)),
        ("FINALE", "Si apre SOLO DOPO IL VOTO", "Prima si leggono ad alta voce le schede di voto e si contano i voti",
         "<h2>Rivelazione</h2>" + adatta(md(C.FINALE_SHARED)) + md(C.FINALE_REVEAL)),
    ]
    for t, sub, note, body in pub:
        parts.append(pkt("PUB-" + t.replace(" ", ""), "Neve Rossa · busta comune", t, sub, note, body))
    # pacchetti privati
    tipi = [("prologo", "PROLOGO", "Si apre quando si apre la busta comune del Prologo"),
            ("atto1", "ATTO 1", "Si apre quando si apre la busta comune dell'Atto 1"),
            ("atto2", "ATTO 2", "Si apre quando si apre la busta comune dell'Atto 2"),
            ("atto3", "ATTO 3", "Si apre quando si apre la busta comune dell'Atto 3")]
    by_letter = sorted(C.ORDER_BASE, key=lambda c: letters[c])
    for c in by_letter:
        L = letters[c]
        for tid, tname, sub in tipi:
            pid = f"P{L}-{tid}"
            body = f"<h2>{tname}: parte privata</h2>" + md(C.PRIV[tid][c])
            parts.append(pkt(pid, "Neve Rossa · pacchetto " + L, f"{L} · {tname}", sub, "Solo per chi ha pescato il personaggio del pacchetto " + L, body, fill.get(pid, 0)))
    # reperti
    for k, r in C.REPERTI.items():
        n = C.REPERTI_ATTO[k]
        parts.append(pkt("REP-" + k, "Neve Rossa · reperto", "REPERTO " + k, f"Si apre quando trovi l'oggetto, dall'ATTO {n}",
                         "Resta attaccato all'oggetto. Se lo trovi prima dell'Atto " + str(n) + ", rimetti tutto dov'era.",
                         f"<h2>{e(r['title'])}</h2>" + md(r["html"])))
    # documenti e materiale (pagine a dimensione fissa, riusate dal PDF base)
    docs = "".join(stampe.pages_documenti())
    ballots = f"""<section class="page"><div class="free" style="padding:10mm 12mm">
<h1 style="font-size:16pt">Materiale di gioco 1/2 <span class="small">(senza spoiler)</span></h1>
<p class="small">Schede di voto: una a testa, si compilano dopo il dolce.</p>
<div class="ballots">{stampe.ballots_html()}</div></div></section>"""
    mat = ballots + stampe.verbale_tabellone_page("Materiale di gioco 2/2")
    body = "".join(parts) + docs + mat
    return body, letters

def render(doc_html, pdf):
    with open(CARTA_HTML, "w", encoding="utf-8") as f:
        f.write(doc_html)
    exe = next(p for p in EDGE if os.path.exists(p))
    if os.path.exists(pdf):
        os.remove(pdf)
    subprocess.run([exe, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--print-to-pdf-no-header",
                    "--virtual-time-budget=5000", "--print-to-pdf=" + pdf, "file:///" + CARTA_HTML.replace("\\", "/")],
                   capture_output=True, timeout=300)

def page_index(pdf):
    import fitz
    d = fitz.open(pdf)
    starts = {}
    for i in range(len(d)):
        for m in re.finditer(r"PKTID-(\S+?)-END", d[i].get_text()):
            starts[m.group(1)] = i
    return starts, len(d)

def lengths(starts, total):
    items = sorted(starts.items(), key=lambda kv: kv[1])
    out = {}
    for j, (pid, st) in enumerate(items):
        nxt = items[j + 1][1] if j + 1 < len(items) else None
        out[pid] = (nxt if nxt is not None else st + 1) - st
    return out

def wrap(body, instr):
    return (f'<!doctype html><html lang="it"><head><meta charset="utf-8"><title>Neve Rossa - versione su carta</title>'
            f'<style>{stampe.CSS}{CSS_CARTA}</style></head><body>{instr}{body}</body></html>')

def build_all():
    tmp = CARTA_PDF + ".tmp.pdf"
    body, letters = build()
    render(wrap(body, instructions(0, (0, ""))), tmp)
    starts, total = page_index(tmp)
    ln = lengths(starts, total)
    groups = {"CARD": [k for k in ln if k.startswith("CARD-")]}
    for t in ("prologo", "atto1", "atto2", "atto3"):
        groups[t] = [k for k in ln if k.startswith("P") and k.endswith("-" + t) and not k.startswith("PUB")]
    fill = {}
    for g, ids in groups.items():
        mx = max(ln[i] for i in ids)
        for i in ids:
            fill[i] = mx - ln[i]
    body, letters = build(fill)
    mx = {g: max(ln[i] for i in ids) for g, ids in groups.items()}
    ca = f"Prologo {mx['prologo']}, Atto 1 {mx['atto1']}, Atto 2 {mx['atto2']}, Atto 3 {mx['atto3']} fogli"
    # secondo passaggio con il numero di pagine corretto in prima pagina
    render(wrap(body, instructions(0, (mx["CARD"], ca))), tmp)
    _, total2 = page_index(tmp)
    render(wrap(body, instructions(total2, (mx["CARD"], ca))), CARTA_PDF)
    os.remove(tmp)
    starts, total = page_index(CARTA_PDF)
    ln = lengths(starts, total)
    return total, ln, letters

if __name__ == "__main__":
    total, ln, letters = build_all()
    print("PDF carta:", CARTA_PDF, total, "pagine")
    for k in sorted(ln):
        print(" ", k, ln[k])
