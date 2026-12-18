# -*- coding: utf-8 -*-
"""
Versione interamente su carta (senza app).
Genera stampe_carta.html -> ../2-DA-CONDIVIDERE/stampe-VERSIONE-CARTA-NON-LEGGERE.pdf
Tutto a colori. Ordine: fogli senza spoiler, altri fogli interi, mezzi fogli da tagliare.
Stampa fronte-retro, lato lungo: ogni pacchetto comincia su una pagina dispari (vedi RETRO).
I pacchetti dello stesso tipo devono avere lo stesso numero di fogli: build_all() lo controlla.
Le foto stanno in immagini/.
"""
import html as H, os, random, re
import contenuto as C
import stampe
from genera import md, headless, stampa_pdf, HERE, OUT

CARTA_HTML = os.path.join(HERE, "stampe_carta.html")
CARTA_PDF = os.path.join(OUT, "stampe-VERSIONE-CARTA-NON-LEGGERE.pdf")
LETTERE = ["A", "B", "C", "D", "E", "F"]

CSS_CARTA = r"""
@page { size: A4; margin: 12mm 0; }
/* fronte-retro: il terzo in basso del retro resta all'esterno dopo la piega, quindi li' non va scritto niente */
@page :left { margin: 12mm 0 102mm; }
@page full { size: A4; margin: 0; }
@page full:left { margin: 0; }
.page { page: full; }
/* niente deve uscire dalla larghezza del foglio: altrimenti Chrome rimpicciolisce tutto il PDF e tagli e pieghe finiscono fuori posto */
.pkt { zoom: .934; padding: 0 13.9mm; position: relative; break-before: page; font-size: 10.4pt; line-height: 1.42; }
.pkt .lab { height: 93.1mm; margin: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;
  background-color: #f3f3f3; background-image: repeating-linear-gradient(45deg, rgba(0,0,0,.10) 0 2px, transparent 2px 7px), repeating-linear-gradient(-45deg, rgba(0,0,0,.08) 0 2px, transparent 2px 9px);
  border-bottom: .35mm dashed #999; box-sizing: border-box; }
.pkt .lab .inner { background: #fff; border: 2.5mm solid #111; padding: 5mm 9mm; max-width: 170mm; }
.pkt .lab .k { font-size: 10.5pt; letter-spacing: .3em; text-transform: uppercase; color: #8a1020; font-weight: 700; }
.pkt .lab .t { font-family: Georgia, serif; font-size: 30pt; font-weight: 800; line-height: 1.05; margin: 2mm 0; }
.pkt .lab .s { font-size: 12.5pt; font-weight: 600; }
.pkt .lab .n { font-size: 9pt; color: #555; margin-top: 2mm; }
/* piega: due tacche nei margini, non sopra il testo */
.pkt .f2 { position: absolute; left: 0; width: 100%; top: 199.1mm; height: .4mm; background: linear-gradient(90deg, transparent 0 5mm, #777 5mm 11mm, transparent 11mm calc(100% - 11mm), #777 calc(100% - 11mm) calc(100% - 5mm), transparent 0); }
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
.pkt .mappa svg { width: 100%; max-width: 135mm; display: block; margin: 2mm auto; color: #111; }
.pkt .filler { break-before: page; page-break-before: always; text-align: center; color: #999; padding-top: 110mm; font-size: 10pt; }
.pkt .badge2 { width: 110mm; height: 45mm; margin: 5mm auto 0; display: flex; flex-direction: column; align-items: center; justify-content: center; border: .5mm dashed #555; border-radius: 4mm; break-inside: avoid; }
.pkt .badge2 .hi { font-size: 11pt; letter-spacing: .25em; text-transform: uppercase; color: #8a1020; }
.pkt .badge2 .nm { font-family: Georgia, serif; font-size: 36pt; font-weight: 800; }
.pkt .slip2 { width: 120mm; margin: 4mm auto 0; border: .4mm dashed #555; padding: 3mm 4mm; font-size: 9pt; break-inside: avoid; }
.pkt .crime { position: static; margin-top: 5mm; height: 70mm; break-inside: avoid; }
.pkt .letter-box { border: 1mm solid #111; text-align: center; padding: 3mm; margin: 2mm 0 3mm; }
.pkt .letter-box .v { font-family: Georgia, serif; font-size: 34pt; font-weight: 800; }
.pkt.regole { font-size: 9.7pt; line-height: 1.36; }
.pkt.regole h2 { margin-top: 0; }
.pkt .foto { margin: 3mm 0; break-inside: avoid; }
.pkt .foto img { display: block; width: 100%; object-fit: cover; border-radius: 1.5mm; }
.foto .cap { font-size: 8.5pt; color: #555; font-style: italic; margin-top: 1mm; }
.pkt .foto img[src*="scale"] { object-position: 50% 92%; }
.pkt .memo { width: 140mm; margin: 4mm auto 0; padding: 3mm 3mm 2mm; background: #fff; border: .3mm solid #999; break-inside: avoid; }
.pkt .memo img { display: block; width: 100%; object-fit: cover; }
.pkt .memo.piccola { float: right; width: 64mm; margin: 0 0 2mm 5mm; padding: 1.5mm 1.5mm .5mm; } .pkt .memo.piccola .cap { font-size: 8pt; }
.pkt.card.stretto { font-size: 9.7pt; line-height: 1.33; } .pkt.stretto h3 { margin-top: 2.4mm; } .pkt.stretto p { margin: 1mm 0; } .pkt.stretto li { margin: .5mm 0; }
.pkt .memo .cap { text-align: center; font-size: 9.5pt; color: #222; }
.pkt .bottom { display: flex; gap: 6mm; justify-content: center; align-items: stretch; margin-top: 4mm; break-inside: avoid; }
.pkt .bottom .badge2 { margin: 0; height: 36mm; width: 100mm; }
.pkt.card { font-size: 10pt; line-height: 1.36; }
.pkt .bottom .slip2 { margin: 0; width: 78mm; padding: 2mm 3mm; font-size: 7.6pt; line-height: 1.12; }
/* una riga minuscola: le stampanti che saltano le pagine vuote sfaserebbero il fronte-retro */
.retro { position: absolute; bottom: 8mm; width: 100%; text-align: center; font-size: 6pt; color: #999; }
/* mezzi fogli */
.duo .half { position: absolute; left: 0; width: 210mm; height: 148.5mm; overflow: hidden; }
.duo .half.a { top: 0; } .duo .half.b { top: 148.5mm; }
.duo .cutline { position: absolute; left: 0; top: 148.5mm; width: 210mm; border-top: .5mm dashed #000; z-index: 3; }
.duo .cutline span { position: absolute; left: 50%; transform: translateX(-50%); top: -2.2mm; background: #fff; font-size: 7.5pt; padding: 0 2mm; }
.half.pkt { zoom: 1; padding: 0; break-before: auto; font-size: 9.6pt; line-height: 1.32; }
.half.pkt .lab { height: 49.5mm; margin: 0; padding-top: 2mm; }
.half.pkt .lab .inner { padding: 2mm 8mm; border-width: 1.6mm; }
.half.pkt .lab .k { font-size: 8pt; } .half.pkt .lab .t { font-size: 20pt; margin: .5mm 0; }
.half.pkt .lab .s { font-size: 10pt; } .half.pkt .lab .n { font-size: 7.8pt; margin-top: .5mm; }
.half.pkt .f2 { left: 0; top: 99mm; }
.half.pkt .corpo { height: 99mm; padding: 1.5mm 13mm 4mm; overflow: hidden; position: relative; }
.half.pkt .stop2 { margin: 0 0 1mm; font-size: 6.5pt; }
.half.pkt h2 { font-size: 12.5pt; margin: 0 0 1mm; } .half.pkt h3 { font-size: 10pt; margin: 1.5mm 0 .3mm; }
.half.pkt p { margin: .7mm 0; } .half.pkt li { margin: .4mm 0; } .half.pkt ul { margin: .5mm 0; } .half.pkt .box { padding: 1mm 3mm; margin: 1.2mm 0; }
.half .rep { display: grid; grid-template-columns: 1fr 84mm; gap: 5mm; } .half .rep img { width: 84mm; height: 84mm; object-fit: cover; border-radius: 1.5mm; }
"""

def e(s):
    return H.escape(s, quote=False)

def sub(txt, coppie):
    """Sostituzioni controllate: se un testo cambia in contenuto.py la generazione si ferma."""
    for a, b in coppie:
        assert a in txt, "testo non trovato: " + a[:70]
        txt = txt.replace(a, b)
    return txt

def pkt(pid, kicker, title, sub_, note, body, stretto=False):
    return (f'<section class="pkt{" card" if pid.startswith("CARD") or pid.endswith("-prologo") else ""}{" stretto" if stretto else ""}"><div class="lab"><div class="inner"><div class="k">{kicker}</div><div class="t">{title}</div>'
            f'<div class="s">{sub_}</div><div class="n">{note}</div></div></div><div class="f2"></div>'
            f'<span class="mk">PKTID-{pid}-END</span><div class="stop2">stop · se stai piegando, non leggere oltre</div>{body}</section>')

def half(pos, pid, kicker, title, sub_, note, body):
    return (f'<div class="half pkt {pos}"><div class="lab"><div class="inner"><div class="k">{kicker}</div><div class="t">{title}</div>'
            f'<div class="s">{sub_}</div><div class="n">{note}</div></div></div><div class="f2"></div>'
            f'<div class="corpo"><span class="mk">PKTID-{pid}-END</span><div class="stop2">stop · se stai piegando, non leggere oltre</div>{body}</div></div>')

# Fronte-retro: ogni pacchetto comincia su una pagina dispari. Chrome non inserisce da solo le pagine bianche,
# quindi dopo ogni pacchetto con un numero dispari di pagine si aggiunge RETRO; build_all() controlla che i conti tornino.
RETRO = '<section class="page"><div class="retro">retro lasciato bianco</div></section>'

def duo(pezzi):
    """Due mezzi fogli per pagina, da tagliare a meta'."""
    out = []
    for i in range(0, len(pezzi), 2):
        due = pezzi[i:i + 2]
        out.append('<section class="page duo">' + "".join(half("ab"[j], *p) for j, p in enumerate(due))
                   + '<div class="cutline"><span>✂ taglia qui</span></div></section>' + RETRO)
    return "".join(out)

def foto(nome, h, cap=""):
    c = f'<div class="cap">{cap}</div>' if cap else ""
    return f'<div class="foto"><img src="immagini/{nome}.jpg" style="height:{h}mm">{c}</div>'

MEMO = {
    "alex": ("alex", "Ore 3:12. BaitBot è in linea.", 72),
    "dani": ("dani", "La sagra, ottobre. «Il corpo è un tempio.»", 100),
    "gabri": ("gabri", "30 dicembre 2016. Il diario era il tuo, la canzone no.", 84),
    "vale": ("vale", "Prima e dopo. La differenza è 27 euro.", 74),
    "fede": ("fede", "L'armadio della cantina. Roba tua.", 96),
    "sasha": ("sasha", "30 dicembre 2016. Nessuno ti guardava.", 44),
}

HIDE_BREVE = """
!g **Come si nasconde.** Hai tre minuti. Prendi dal sacchetto solo le cose indicate qui sopra, senza aprire i fogli piegati. Il posto deve essere a vista o quasi, trovabile in due o tre minuti senza spostare mobili. Mai vicino a stufe, camini, candele, forni o prese elettriche, mai su balconi, in valigie o in borse. Nel turno 1 chi aspetta sta nell'ingresso, rivolto verso la porta di casa; nel turno 2 in cucina con la porta chiusa. Ricordati il punto: se nessuno trova l'oggetto, guiderai la ricerca. Quello che nascondi non è una prova del delitto contro di te.
"""

def regole_carta():
    r = sub(C.RULES, [
        ("il nome del personaggio, un codice e un badge.", "il nome del personaggio, la lettera del suo mazzetto di pacchetti e un badge."),
        ("- Il codice si inserisce nell'app (nella versione su carta: si prende il pacchetto con la lettera indicata). Non mostrarlo a nessuno.",
         "- Prendi il mazzetto con la tua lettera. Ogni pacchetto si apre quando si apre la busta comune con lo stesso nome."),
        ("Lo schermo o il foglio privato non si mostrano.", "I fogli privati non si mostrano."),
        ("- Oggetti con cartellino: il codice si inserisce nell'app, sezione Reperti (nella versione su carta il foglio del reperto è attaccato all'oggetto). Non inserire il codice di un oggetto che hai nascosto tu.",
         "- Il foglio del reperto è attaccato all'oggetto: lo apre chi trova l'oggetto. L'oggetto vero fa solo da segnaposto: contano la foto e il testo del foglio."),
        ("\n- Telefono scarico: usate quello di un'altra persona, premete «Ricomincia», inserite il vostro codice e le parole d'ordine delle buste già aperte.", ""),
    ])
    return r

def base_carta(c):
    b = sub(C.BASE[c], [(C.HIDE_RULES, HIDE_BREVE)])
    return b.replace(" con cartellino", " con il foglio attaccato")

def adatta(htmltxt):
    """Adatta l'HTML dell'app alla carta."""
    htmltxt = re.sub(r'<div data-w="pin"[^>]*></div>',
                     '<div class="box gold"><p><b>Il telefono è nella busta TELEFONO.</b> Chi pensa di avere il PIN lo dice ad alta voce. Un\'altra persona apre la busta e legge <b>solo la prima riga</b>: se il PIN è giusto, legge tutto ad alta voce; se è sbagliato, richiude. Tre errori della stessa persona: due minuti di attesa.</p></div>', htmltxt)
    return htmltxt.replace('<div data-w="reveal"></div>', '')

def instructions(z):
    """z: numeri di pagina delle zone, misurati sul PDF."""
    def r(a, b):
        return f"{a}" if a == b else f"{a}-{b}"
    return f"""
<section class="page"><div class="free" style="padding:12mm 15mm">
<h1 style="font-size:20pt">Neve Rossa · istruzioni di stampa</h1>
<p class="small">Le pagine {r(1, z["libere"])} non contengono niente della storia: si possono guardare. <b>Tutte le altre no, se giochi anche tu.</b></p>
<h3 style="margin:3mm 0 1mm">Per chi stampa</h3>
<table class="score" style="font-size:10pt">
<tr><th>Pagine</th><th>Dopo la stampa</th></tr>
<tr><td>{r(1, z["interi"])}</td><td>fogli interi</td></tr>
<tr><td>{r(z["interi"] + 1, z["tot"])}</td><td><b>da tagliare a metà</b> sulla linea tratteggiata</td></tr>
</table>
<p style="margin:2mm 0">Tutto il file <b>a colori</b>, A4, <b>fronte-retro, capovolgi sul lato lungo</b>, scala 100% («dimensioni effettive»), carta da 100 g se c'è. Sono <b>{z["tot"] // 2} fogli</b>.</p>
<p class="small">Le {z["bianche"]} pagine con scritto «retro lasciato bianco» servono: non toglierle e non saltarle, altrimenti i fogli si sfasano.</p>
<h3 style="margin:4mm 0 1mm">Per chi piega</h3>
<ol class="steps">
<li>Guarda solo le <b>fasce grigie con l'etichetta</b> e non girare i fogli: alcuni sono scritti anche dietro. Un foglio senza etichetta appartiene al pacchetto che lo precede.</li>
<li><b>Piega in tre</b> ogni pacchetto, tutto insieme: il terzo in basso verso l'alto con la stampa all'interno, poi il blocco all'indietro, dietro l'etichetta. Le tacche ai lati segnano la piega in basso. Chiudi con un pezzo di nastro. I mezzi fogli si piegano allo stesso modo.</li>
</ol>
<table class="score" style="font-size:9.3pt;margin-top:3mm">
<tr><th>Etichetta</th><th>Quanti</th><th>Cosa farne</th></tr>
<tr><td>Regole, schede di voto, verbale</td><td>3 fogli</td><td>Non si piegano. Si ritagliano le 6 schede; il verbale è dietro questo foglio e resta intero sul tavolo.</td></tr>
<tr><td>PERSONAGGIO</td><td>6, un foglio ciascuno</td><td>In 6 buste identiche senza scritte. Si mescolano e si pescano all'arrivo.</td></tr>
<tr><td>A … F (Prologo, Atto 1, 2, 3)</td><td>24, di cui 18 mezzi fogli</td><td>6 mazzetti, uno per lettera, con un elastico: in ognuno i 4 pacchetti di quella lettera.</td></tr>
<tr><td>PROLOGO, ATTO 1, ATTO 2, ATTO 3, TELEFONO, FINALE</td><td>6</td><td>Le buste comuni: le tiene chi organizza, si aprono quando dice l'etichetta e si leggono tutti insieme.</td></tr>
<tr><td>DOCUMENTO D1 … D6</td><td>6 fogli</td><td>Nel sacchetto degli oggetti. <b>D3 e D4 dentro la scatola di latta.</b></td></tr>
<tr><td>REPERTO O1 … O4</td><td>4 mezzi fogli</td><td>Ognuno, piegato, si attacca con il nastro al suo oggetto: <b>O1</b> ciabatta multipresa, <b>O2</b> scatola di latta, <b>O3</b> mazzo di chiavi, <b>O4</b> vaschetta vuota.</td></tr>
</table>
<h3 style="margin:4mm 0 1mm">Per chi porta gli oggetti (non sono nel PDF)</h3>
<ol class="steps" style="font-size:9.6pt;line-height:1.35">
<li><b>Procura:</b> una ciabatta multipresa o prolunga vecchia (non si collega), una scatola di latta con coperchio, 2-4 chiavi vecchie su un anello, una vaschetta di plastica da affettato vuota e lavata. Poi 6 buste uguali, 6 elastici, nastro, forbici, 6 penne, 6 spille da balia, un sacchetto e una ciotola.</li>
<li><b>Prima della cena</b> attacca a ogni oggetto il suo foglio REPERTO piegato e chiuso, e metti D3 e D4 piegati nella scatola di latta.</li>
<li><b>Nel sacchetto</b> metti i 4 oggetti e i fogli D1, D2, D5, D6: 8 pezzi in tutto.</li>
<li><b>La sera</b> appoggia il sacchetto in salotto. Dopo l'estrazione dei personaggi ognuno prende di nascosto le cose scritte sulla propria scheda e le nasconde in casa, subito o prima del dolce. Durante la cena si cercano.</li>
</ol>
</div></section>"""

def mark(pid):
    return f'<span class="mk" style="position:absolute;color:#fff;font-size:1pt">PKTID-{pid}-END</span>'

def con_mark(pagina, pid):
    return re.sub(r'(<section class="page">)', lambda m: m.group(1) + mark(pid), pagina, count=1)

def build():
    rnd = random.Random(C.CODES["alex"] + "carta")   # assegnazione lettere stabile
    letters = dict(zip(C.ORDER_BASE, rnd.sample(LETTERE, 6)))
    order_cards = sorted(C.ORDER_BASE, key=lambda c: rnd.random())
    by_letter = sorted(C.ORDER_BASE, key=lambda c: letters[c])
    parts = []
    # ---- 1. senza spoiler, B/N
    parts.append(con_mark(stampe.verbale_tabellone_page("Verbale e tabellone"), "VERBALE"))   # retro delle istruzioni
    parts.append('<section class="pkt regole"><span class="mk">PKTID-REGOLE-END</span><h2>Neve Rossa · regole</h2>' + md(regole_carta()) + md(C.HOWTO.split('\nGli orari')[0]) + '</section>')
    parts.append(con_mark(f"""<section class="page"><div class="free" style="padding:10mm 12mm">
<h1 style="font-size:16pt">Schede di voto <span class="small">(senza spoiler)</span></h1>
<p class="small">Da ritagliare: una a testa, si compilano dopo il dolce.</p>
<div class="ballots">{stampe.ballots_html()}</div></div></section>""", "SCHEDE") + RETRO)
    # ---- 2. fogli interi
    for c in order_cards:
        name = C.NAMES[c]; short = name.split()[0]
        slip = ('<div class="slip2">' + stampe.SLIP_ALEX.split('>', 1)[1].rsplit('</div>', 1)[0] + '</div>') if c == "alex" else ""
        body = (f'<div class="pname" style="margin-top:0;font-size:28pt">{e(name)}</div><div class="ptag" style="margin-bottom:2mm">«{e(C.TAGLINES[c])}»</div>'
                f'<div class="letter-box" style="padding:1.5mm;margin:1mm 0"><span class="small">Il tuo mazzetto di pacchetti è quello con la lettera </span><span class="v" style="font-size:24pt;margin-left:3mm">{letters[c]}</span></div>'
                + md(base_carta(c)) +
                f'<div class="bottom"><div class="badge2"><div class="hi">Ciao, sono</div><div class="nm">{e(short.upper())}</div></div>{slip}</div>')
        parts.append(pkt("CARD-" + c, "Neve Rossa", "PERSONAGGIO", "Pesca un pacchetto a caso. Aprilo in disparte.",
                         "6 pacchetti identici · non aprire prima dell'estrazione", body) + RETRO)
    for c in by_letter:
        L = letters[c]; img, cap, alt = MEMO[c]
        memo = f'<div class="memo{" piccola" if c == "sasha" else ""}"><img src="immagini/{img}.jpg" style="height:{alt}mm"><div class="cap">{cap}</div></div>'
        testo = md(C.PRIV["prologo"][c])
        testo = sub(testo, [("<h3>La tua versione</h3>", memo + "<h3>La tua versione</h3>")]) if c == "sasha" else testo + memo
        body = "<h2>PROLOGO: parte privata</h2>" + testo
        parts.append(pkt(f"P{L}-prologo", "Neve Rossa · pacchetto " + L, f"{L} · PROLOGO", "Si apre quando si apre la busta comune del Prologo",
                         "Solo per chi ha pescato il personaggio del pacchetto " + L, body, stretto=(c in ("sasha", "alex", "vale"))))
    # ---- buste comuni e documenti
    comune = "Neve Rossa · busta comune"
    crime = ('<div class="crime"><div class="in"><div class="b">SCENA DEL CRIMINE</div><div style="font-size:16pt;font-weight:800">LA CANTINA</div>'
             '<div style="font-size:10pt;margin-top:2mm">Qui, alle 19:40 del 30 dicembre 2026, è stato trovato Ludovico «Ludo» Zanardi.<br>Non toccare niente. I carabinieri arrivano all\'alba.</div></div></div>')
    parts.append(pkt("PUB-PROLOGO", comune, "PROLOGO", "Si apre all'APERITIVO", "Quando tutti hanno aperto il proprio personaggio e i nascondigli sono fatti",
                     "<h2>Prologo</h2>" + foto("baita", 70) + adatta(md(C.PROLOGO_SHARED)) + "<p class='small'>Ritagliate il cartello qui sotto.</p>" + crime) + RETRO)
    a1 = md(C.ATTO1_SHARED)
    fatti = re.search(r'<div class="box gold">(?:(?!</div>).)*Fatti accertati.*?</div>', a1, re.S).group(0)
    a1 = sub(a1, [(fatti, ""), ("<h3>Prima del secondo</h3>", fatti + foto("scale", 72, "Il ferro da stiro in fondo alle scale. Foto fatta da Dani: Ludo è a sinistra, fuori dall'inquadratura.")
                  + foto("nicchia", 72, "La nicchia aperta e il segno lasciato dalla cassetta di marmellate.") + "<h3>Prima del secondo</h3>")])
    parts.append(pkt("PUB-ATTO1", comune, "ATTO 1", "Si apre quando arriva il PRIMO", "Non prima", "<h2>Atto 1. La cantina</h2>" + a1))
    a2 = sub(md(C.ATTO2_SHARED), [("<h3>Prima del dolce</h3>", foto("camera", 118, "La camera di Ludo, come l'avete trovata.") + "<h3>Prima del dolce</h3>")])
    parts.append(pkt("PUB-ATTO2", comune, "ATTO 2", "Si apre quando arriva il SECONDO", "Non prima", "<h2>Atto 2. Dieci anni dopo</h2>" + a2))
    parts.append(pkt("PUB-ATTO3", comune, "ATTO 3", "Si apre quando arriva il DOLCE", "Non prima",
                     "<h2>Atto 3. Prima di mezzanotte</h2>" + adatta(md(sub(C.ATTO3_SHARED, [("Chi pensa di avere il PIN lo prova. Dopo tre errori la stessa persona aspetta due minuti. Chi lo sblocca legge a tutti quello che trova.", "")])))) + RETRO)
    parts.append(pkt("PUB-TELEFONO", comune, "TELEFONO", "Si apre solo nell'Atto 3", "Quando qualcuno dice ad alta voce un PIN di sei cifre. Chi apre legge solo la prima riga.",
                     f'<div class="big">PIN giusto: {C.PIN}</div><p style="text-align:center"><b>Se il PIN detto ad alta voce non è questo, richiudete subito senza leggere oltre.</b></p><p style="text-align:center">Se è giusto, il contenuto è sul foglio successivo.</p></section>' + RETRO + '<section class="pkt"><h2>Il telefono di Ludo</h2><p>Chi ha aperto la busta legge tutto ad alta voce.</p>'
                     + md(C.PHONE) + foto("telefono", 108)) + RETRO)
    parts.append(pkt("PUB-FINALE", comune, "FINALE", "Si apre SOLO DOPO IL VOTO", "Prima leggete i nomi sulle schede, contate i voti e ascoltate chi vuole confessare",
                     "<h2>Rivelazione</h2>" + adatta(md(C.FINALE_SHARED.split("!w")[0])) + sub(md(C.FINALE_REVEAL), [("<h3>Dopo</h3>", '<h3 style="break-before:page">Dopo</h3>')])) + RETRO)
    for i, d in enumerate(stampe.pages_documenti()):
        parts.append(con_mark(d, f"DOC-D{i + 1}") + RETRO)
    # ---- 3. mezzi fogli, da tagliare
    pezzi = []
    for c in by_letter:
        L = letters[c]
        for n in (1, 2, 3):
            pezzi.append((f"P{L}-atto{n}", "Neve Rossa · pacchetto " + L, f"{L} · ATTO {n}", "Si apre DOPO aver letto a tutti il telefono" if n == 3 else f"Si apre quando si apre la busta comune dell'Atto {n}",
                          "Solo per chi ha pescato il personaggio del pacchetto " + L, f"<h2>Atto {n}: parte privata</h2>" + md(C.PRIV[f"atto{n}"][c])))
    parts.append(duo(pezzi))
    nomi = {"O1": "ciabatta", "O2": "latta", "O3": "chiavi", "O4": "vaschetta"}
    rep = []
    for k, r in C.REPERTI.items():
        n = C.REPERTI_ATTO[k]
        rep.append(("REP-" + k, "Neve Rossa · reperto", "REPERTO " + k, f"Si apre quando trovi l'oggetto, dall'ATTO {n}",
                    f"Resta attaccato all'oggetto. Se lo trovi prima dell'Atto {n}, rimetti tutto dov'era.",
                    f'<div class="rep"><div><h2>{e(r["title"].replace("Reperto: ", "").capitalize())}</h2>{md(r["html"])}</div><img src="immagini/{nomi[k]}.jpg"></div>'))
    parts.append(duo(rep))
    return "".join(parts), letters

def render(doc_html, pdf):
    with open(CARTA_HTML, "w", encoding="utf-8") as f:
        f.write(doc_html)
    stampa_pdf(CARTA_HTML, pdf)

def testi(pdf):
    """Testo di ogni pagina, con pymupdf o con pypdfium2 (quello che c'e')."""
    try:
        import pymupdf
        with pymupdf.open(pdf) as d:
            return [p.get_text() for p in d]
    except ImportError:
        import pypdfium2
        d = pypdfium2.PdfDocument(pdf)
        try:
            return [p.get_textpage().get_text_range() for p in d]
        finally:
            d.close()

def page_index(pdf):
    starts = {}
    pagine = testi(pdf)
    for i, t in enumerate(pagine):
        for m in re.finditer(r"PKTID-(\S+?)-END", t):
            starts[m.group(1)] = i
    return starts, len(pagine)

def lengths(starts, total):
    items = sorted(starts.items(), key=lambda kv: kv[1])
    out = {}
    for j, (pid, st) in enumerate(items):
        nxt = items[j + 1][1] if j + 1 < len(items) else None
        out[pid] = (nxt if nxt is not None else st + 2) - st
    return out

def wrap(body, instr):
    return (f'<!doctype html><html lang="it"><head><meta charset="utf-8"><title>Neve Rossa - versione su carta</title>'
            f'<style>{stampe.CSS}{CSS_CARTA}</style></head><body>{instr}{body}</body></html>')

# ---------------------------------------------------------------- controlli
CHECK_JS = """<script>window.addEventListener('load',function(){var o=[];
document.querySelectorAll('.page,.half,.corpo,.content,.ballot').forEach(function(x){
  if(x.scrollHeight>x.clientHeight+2){var m=(x.textContent.match(/PKTID-(\\S+?)-END/)||[])[1]; o.push(x.className+' '+m+' +'+(x.scrollHeight-x.clientHeight)+'px');}});
document.querySelectorAll('img').forEach(function(i){ if(!i.naturalWidth) o.push('immagine mancante '+i.getAttribute('src')); });
var p=document.createElement('pre'); p.id='CHK'; p.textContent='CHK['+o.join(' | ')+']'; document.body.appendChild(p);});</script>"""

def controlla(doc_html):
    """Testi tagliati nei riquadri a dimensione fissa e immagini mancanti."""
    tmp = os.path.join(HERE, "_controllo.html")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(doc_html.replace("</body>", CHECK_JS + "</body>"))
    try:
        r = headless(["--virtual-time-budget=5000", "--dump-dom", "file:///" + tmp.replace("\\", "/")], timeout=60)
    finally:
        os.remove(tmp)
    m = re.search(r'<pre id="CHK">CHK\[(.*?)\]</pre>', r.stdout.decode("utf-8", "replace"), re.S)
    return H.unescape(m.group(1)) if m else "controllo non eseguito"

def zone(pdf):
    st, tot = page_index(pdf)
    bianche = sum("retro lasciato bianco" in t for t in testi(pdf)[1:])   # la prima pagina nomina la scritta ma non e' bianca
    primo_mezzo = min(v for k, v in st.items() if re.fullmatch(r"P[A-F]-atto\d", k))
    z = {"libere": st["SCHEDE"] + 2, "interi": primo_mezzo, "tot": tot, "bianche": bianche}
    return z, st

def build_all():
    tmp = CARTA_PDF + ".tmp.pdf"
    body, letters = build()
    render(wrap(body, instructions({"libere": 1, "interi": 2, "tot": 4, "bianche": 0})), tmp)
    z, _ = zone(tmp)
    os.remove(tmp)
    doc = wrap(body, instructions(z))
    render(doc, tmp)
    z2, starts = zone(tmp)
    assert z2 == z, (z, z2)
    problemi = controlla(doc)
    if problemi:
        print("ATTENZIONE:", problemi)
    ln = lengths(starts, z["tot"])
    storti = [k for k, i in starts.items() if i % 2 and k != "VERBALE"]
    assert not storti and z["tot"] % 2 == 0, ("pacchetti che non iniziano su una pagina dispari", storti, z["tot"])
    for pref, suff in (("CARD-", ""), ("P", "-prologo")):
        misure = {k: v for k, v in ln.items() if k.startswith(pref) and k.endswith(suff) and not k.startswith("PUB")}
        assert len(set(misure.values())) == 1, ("pacchetti con numero di fogli diverso", misure)
    os.replace(tmp, CARTA_PDF)   # solo se tutti i controlli sono passati
    return z["tot"], ln, letters

if __name__ == "__main__":
    total, ln, letters = build_all()
    print("PDF carta:", CARTA_PDF, total, "pagine")
    for k in sorted(ln):
        print(" ", k, ln[k])
