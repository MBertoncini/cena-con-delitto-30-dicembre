# -*- coding: utf-8 -*-
"""Costruisce stampe.html (A4, una pagina per foglio, piegatura in tre con etichetta in alto)."""
import html as H, random, re
import contenuto as C

def e(s):
    return H.escape(s, quote=False)

SUN = ('<svg class="sun" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="7" fill="none" stroke="currentColor" stroke-width="2.4"/>'
       + "".join('<line x1="20" y1="3" x2="20" y2="9" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" transform="rotate(%d 20 20)"/>' % a for a in range(0, 360, 45))
       + '</svg>')
HALFSUN = ('<svg class="sun" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 13 A7 7 0 0 0 20 27" fill="none" stroke="currentColor" stroke-width="2.4"/>'
           + "".join('<line x1="20" y1="3" x2="20" y2="9" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" transform="rotate(%d 20 20)"/>' % a for a in (180, 225, 270, 315))
           + '</svg>')

def mano(txt, seme=1, forza=1.0):
    """Scrittura a mano meno regolare: ogni parola e' un po' storta e un po' fuori riga."""
    rnd = random.Random(seme)
    def lettera(m):
        return (f'<i style="transform:rotate({rnd.uniform(-5, 5) * forza:.1f}deg) translateY({rnd.uniform(-.22, .22) * forza:.2f}mm) '
                f'scale({rnd.uniform(.93, 1.06):.2f},{rnd.uniform(.92, 1.1):.2f})">{m.group(0)}</i>')
    def parola(m):
        r, y, x = rnd.uniform(-1.6, 1.6) * forza, rnd.uniform(-.55, .55) * forza, rnd.uniform(.97, 1.035)
        dentro = re.sub(r"&\w+;|[^\s&]", lettera, m.group(0))
        return f'<span class="w" style="transform:rotate({r:.2f}deg) translateY({y:.2f}mm) scale({x:.3f})">{dentro}</span>'
    pezzi = re.split(r"(<svg.*?</svg>|<[^>]+>)", txt, flags=re.S)
    return "".join(p if p.startswith("<") else re.sub(r"[^\s]+", parola, p) for p in pezzi)

CSS = r"""
@page { size: A4; margin: 0; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
html, body { margin: 0; padding: 0; }
body { font-family: "Segoe UI", Arial, sans-serif; color: #1b1b1b; }
.page { width: 210mm; height: 297mm; position: relative; overflow: hidden; page-break-after: always; break-after: page; background: #fff; }
.page:last-child { page-break-after: auto; break-after: auto; }
.label { position: absolute; left: 0; top: 0; width: 210mm; height: 99mm; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;
  background-color: #f3f3f3;
  background-image: repeating-linear-gradient(45deg, rgba(0,0,0,.10) 0 2px, transparent 2px 7px), repeating-linear-gradient(-45deg, rgba(0,0,0,.08) 0 2px, transparent 2px 9px); }
.label .inner { background: #fff; border: 2.5mm solid #111; padding: 6mm 10mm; max-width: 175mm; }
.label .k { font-size: 11pt; letter-spacing: .35em; text-transform: uppercase; color: #8a1020; font-weight: 700; }
.label .t { font-family: Georgia, serif; font-size: 34pt; font-weight: 800; line-height: 1.05; margin: 2mm 0; }
.label .s { font-size: 13pt; font-weight: 600; }
.label .n { font-size: 9pt; color: #555; margin-top: 2mm; }
.fold { position: absolute; left: 0; width: 210mm; border-top: 0.35mm dashed #999; }
.fold span { position: absolute; right: 4mm; top: -3.2mm; background: #fff; font-size: 7pt; color: #888; padding: 0 1.5mm; }
.f1 { top: 99mm; } .f2 { top: 198mm; }
.content { position: absolute; left: 0; top: 99mm; width: 210mm; height: 198mm; padding: 9mm 12mm 8mm; }
.stop { font-size: 8pt; color: #a00; text-transform: uppercase; letter-spacing: .2em; text-align: center; margin-bottom: 3mm; }
.free { padding: 14mm 16mm; }
h1 { font-family: Georgia, serif; margin: 0 0 3mm; }
.small { font-size: 9pt; color: #444; }
.note { font-size: 8.5pt; color: #555; font-style: italic; margin-top: 3mm; }
.pw { border: 1mm solid #111; padding: 4mm; text-align: center; margin: 3mm 0 4mm; }
.pw .l { font-size: 10pt; letter-spacing: .3em; text-transform: uppercase; }
.pw .v { font-family: Consolas, monospace; font-size: 30pt; font-weight: 800; letter-spacing: .12em; }
.steps { font-size: 10.5pt; line-height: 1.45; margin: 0; padding-left: 5mm; }
.card2 { border: .5mm solid #333; border-radius: 3mm; padding: 4mm 5mm; font-size: 10pt; line-height: 1.4; }
.card2 h3 { margin: 0 0 1.5mm; font-size: 12.5pt; }
.cut { border: .4mm dashed #777; }
/* personaggio */
.pname { font-family: Georgia, serif; font-size: 34pt; font-weight: 800; text-align: center; margin: 2mm 0 0; }
.ptag { text-align: center; font-style: italic; font-size: 12pt; color: #444; margin-bottom: 4mm; }
.slip { position: absolute; right: 12mm; bottom: 12mm; width: 88mm; border: .4mm dashed #555; padding: 3mm 4mm; font-size: 8.4pt; line-height: 1.3; }
.badge { position: absolute; left: 45mm; bottom: 14mm; width: 120mm; height: 52mm; display: flex; flex-direction: column; align-items: center; justify-content: center; border: .5mm dashed #555; border-radius: 4mm; }
.badge .hi { font-size: 12pt; letter-spacing: .25em; text-transform: uppercase; color: #8a1020; }
.badge .nm { font-family: Georgia, serif; font-size: 40pt; font-weight: 800; }
/* scena del crimine */
.crime { position: absolute; left: 12mm; right: 12mm; bottom: 10mm; height: 80mm; border: 1mm dashed #555; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;
  background: repeating-linear-gradient(-45deg, #f5d400 0 12mm, #111 12mm 24mm); }
.crime .in { background: #fff; padding: 4mm 8mm; border: 1mm solid #111; }
.crime .b { font-size: 28pt; font-weight: 900; letter-spacing: .05em; }
/* documenti */
.sun { width: 9mm; height: 9mm; vertical-align: middle; }
.postit { width: 120mm; margin: 10mm auto 0; padding: 12mm 10mm; background: #fff7a8; box-shadow: 1mm 1.5mm 2mm rgba(0,0,0,.25); transform: rotate(-2deg);
  font-family: "Bradley Hand ITC", "Segoe Print", cursive; color: #138a3c; font-size: 22pt; line-height: 1.25; font-weight: 700; }
.receipt { width: 78mm; margin: 2mm auto 0; padding: 6mm 6mm 8mm; background: #fbfbf7; border: .3mm solid #ccc; font-family: Consolas, "Courier New", monospace; font-size: 8.6pt; line-height: 1.32; position: relative; }
.receipt .c { text-align: center; } .receipt .r { display: flex; justify-content: space-between; }
.receipt hr { border: 0; border-top: .3mm dashed #888; margin: 2mm 0; }
.scribble { font-family: "Mistral", "Rage Italic", cursive; color: #1a2a7a; font-size: 14pt; line-height: 1.15; transform: rotate(-4deg); margin-top: 3mm; }
.letters { display: grid; grid-template-columns: 1fr 1fr; gap: 5mm; }
.letter { padding: 5mm 5mm 4mm; background: #fffdf6; border: .3mm solid #d8d2c0; box-shadow: .6mm .8mm 1.2mm rgba(0,0,0,.18); font-size: 11.2pt; line-height: 1.32; }
.letter .who { font-family: "Segoe UI", sans-serif; font-size: 7.5pt; letter-spacing: .15em; text-transform: uppercase; color: #777; margin-bottom: 1.5mm; }
.lt-alex { font-family: "Ink Free", cursive; color: #138a3c; transform: rotate(-.8deg); }
.lt-dani { font-family: "Comic Sans MS", sans-serif; color: #555; text-transform: uppercase; font-size: 9.6pt; transform: rotate(.7deg); }
.lt-vale { font-family: "Kristen ITC", cursive; color: #6a2a8a; font-size: 10.4pt; transform: rotate(.5deg); }
.lt-fede { font-family: "Segoe Print", cursive; color: #111; font-size: 10.2pt; transform: rotate(-.6deg); }
.w, .w i { display: inline-block; font-style: normal; }
.lt-ludo { font-family: "Mistral", "Rage Italic", cursive; color: #111; font-size: 13.2pt; line-height: 1.18; transform: rotate(.4deg); }
.lt-gabri { font-family: "Segoe Script", cursive; color: #c0186a; font-size: 11pt; }
.green-env { background: #1f7a3f; color: #fff; padding: 4mm 5mm; border-radius: 1mm; box-shadow: .6mm .8mm 1.2mm rgba(0,0,0,.25); }
.green-env .top { font-family: "Bradley Hand ITC", cursive; font-size: 15pt; font-weight: 700; }
.seed { background: #fffef4; color: #138a3c; padding: 3mm 4mm; margin-top: 3mm; font-family: "Bradley Hand ITC", cursive; font-size: 14pt; font-weight: 700; display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 1mm 4mm; }
.seed .sun { width: 5mm; height: 5mm; }
.capsule-h { text-align: center; font-family: Georgia, serif; font-size: 12pt; letter-spacing: .2em; text-transform: uppercase; margin-bottom: 4mm; }
.notebook { background: #fffef8; border: .3mm solid #d8d2c0; border-left: 1mm solid #e88; padding: 3mm 5mm 3mm 7mm; box-shadow: .6mm .8mm 1.2mm rgba(0,0,0,.18);
  font-family: "Mistral", "Rage Italic", cursive; font-size: 13.4pt; line-height: 1.42; color: #111; }
.burn-wrap { display: flex; justify-content: center; margin-top: 6mm; }
.burn { width: 150mm; padding: 14mm 16mm 16mm; background: radial-gradient(ellipse at 50% 45%, #f4ead2 0%, #eadbb5 55%, #b98a4a 78%, #4a2a10 92%, #120800 100%);
  clip-path: polygon(3% 12%, 10% 4%, 22% 8%, 31% 1%, 44% 6%, 57% 2%, 66% 9%, 79% 3%, 93% 10%, 98% 24%, 95% 38%, 99% 52%, 94% 66%, 97% 81%, 88% 93%, 74% 97%, 61% 92%, 48% 99%, 33% 94%, 20% 98%, 9% 90%, 2% 76%, 5% 60%, 1% 45%, 4% 30%);
  font-family: "Bradley Hand ITC", cursive; color: #13803a; font-size: 15pt; font-weight: 700; line-height: 1.45; }
.fridge { zoom: 1.22; position: relative; width: 150mm; height: 112.5mm; margin: 0 auto; overflow: hidden; border-radius: 2mm; }
.burnphoto img { position: absolute; inset: 0; width: 100%; height: 100%; }
.fridge img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
.fridge .pt { position: absolute; left: 42.5mm; top: 27mm; width: 67mm; height: 64mm; display: flex; flex-direction: column; justify-content: center;
  font-family: "Bradley Hand ITC", "Segoe Print", cursive; color: #0f7a33; font-size: 19pt; line-height: 1.2; font-weight: 700; transform: rotate(-1deg); }
.burnphoto { position: relative; width: 168mm; height: 126mm; margin: -2mm auto 0; overflow: hidden;
  background: repeating-linear-gradient(#f6efdd 0 9.6mm, #cfd8dc 9.6mm 9.8mm); }
.burnphoto .bt { position: absolute; left: 4mm; right: -30mm; top: 12.2mm; white-space: nowrap;
  font-family: "Bradley Hand ITC", cursive; color: #13803a; font-size: 18pt; font-weight: 700; line-height: 9.8mm; }
.burnphoto .sun { width: 10mm; height: 10mm; }
.burn .gap { color: #6b4a22; font-family: Georgia, serif; font-weight: 400; font-size: 11pt; }
.burn .faded { opacity: .45; }
table.score { border-collapse: collapse; width: 100%; font-size: 10pt; }
table.score th, table.score td { border: .3mm solid #333; padding: 2.2mm 2mm; text-align: center; }
table.score td:first-child { text-align: left; font-weight: 700; }
.ballots { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; }
.ballot { border: .4mm dashed #555; padding: 2.5mm 4mm; font-size: 8.4pt; height: 58mm; }
.mappa svg { width: 100%; max-width: 120mm; display: block; margin: 2mm auto; color: #111; }
.ballot b { font-size: 10pt; }
.ballot .ln { border-bottom: .3mm solid #999; height: 5mm; }
.tags { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; margin-bottom: 6mm; }
.tag { border: .5mm dashed #333; padding: 3mm 4mm; font-size: 9pt; }
.tag .c { font-family: Consolas, monospace; font-size: 16pt; font-weight: 800; letter-spacing: .1em; }
"""

def fold_page(kicker, title, sub, note, content_html):
    return f"""
<section class="page">
  <div class="label"><div class="inner"><div class="k">{kicker}</div><div class="t">{title}</div><div class="s">{sub}</div><div class="n">{note}</div></div></div>
  <div class="fold f1"><span>piega qui</span></div><div class="fold f2"><span>piega qui</span></div>
  <div class="content"><div class="stop">⚠ stop · se stai piegando, non leggere oltre questa riga ⚠</div>{content_html}</div>
</section>"""

# ---------------------------------------------------------------------------
def page_istruzioni():
    diag = """
<svg viewBox="0 0 520 190" width="100%" style="max-width:170mm;display:block;margin:4mm auto">
 <g font-family="Segoe UI, Arial" font-size="12">
  <rect x="10" y="10" width="90" height="150" fill="#fff" stroke="#111" stroke-width="2"/>
  <rect x="10" y="10" width="90" height="50" fill="#ddd"/><text x="55" y="40" text-anchor="middle" font-weight="700">ETICHETTA</text>
  <line x1="10" y1="60" x2="100" y2="60" stroke="#888" stroke-dasharray="4 3"/><line x1="10" y1="110" x2="100" y2="110" stroke="#888" stroke-dasharray="4 3"/>
  <text x="55" y="90" text-anchor="middle" fill="#999">contenuto</text><text x="55" y="140" text-anchor="middle" fill="#999">contenuto</text>
  <text x="55" y="180" text-anchor="middle" font-weight="700">0 · foglio stampato</text>
  <path d="M120 85 L150 85" stroke="#111" stroke-width="2" marker-end="url(#a)"/>
  <rect x="170" y="10" width="90" height="100" fill="#fff" stroke="#111" stroke-width="2"/>
  <rect x="170" y="10" width="90" height="50" fill="#ddd"/><text x="215" y="40" text-anchor="middle" font-weight="700">ETICHETTA</text>
  <rect x="170" y="60" width="90" height="50" fill="#f6f6f6" stroke="#111" stroke-width="2"/><text x="215" y="90" text-anchor="middle" fill="#666">retro bianco</text>
  <path d="M270 140 C 250 170, 200 170, 215 115" fill="none" stroke="#c00" stroke-width="2" marker-end="url(#r)"/>
  <text x="215" y="180" text-anchor="middle" font-weight="700">1 · terzo in basso SU</text>
  <path d="M290 85 L320 85" stroke="#111" stroke-width="2" marker-end="url(#a)"/>
  <rect x="340" y="10" width="90" height="50" fill="#ddd" stroke="#111" stroke-width="2"/><text x="385" y="40" text-anchor="middle" font-weight="700">ETICHETTA</text>
  <path d="M440 75 C 470 70, 470 30, 440 25" fill="none" stroke="#c00" stroke-width="2" marker-end="url(#r)"/>
  <text x="430" y="95" text-anchor="middle" font-size="11">il blocco piegato va</text><text x="430" y="110" text-anchor="middle" font-size="11">DIETRO l'etichetta</text>
  <text x="385" y="180" text-anchor="middle" font-weight="700">2 · tutto DIETRO</text>
 </g>
 <defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#111"/></marker>
 <marker id="r" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#c00"/></marker></defs>
</svg>"""
    return f"""
<section class="page"><div class="free">
<h1>Neve Rossa · istruzioni di stampa</h1>
<p class="small">Questa pagina non contiene niente del gioco: puoi leggerla. <b>Le altre no</b> (tranne le ultime due, il «materiale di gioco»).</p>
<ol class="steps">
<li><b>Stampa tutto</b>: A4, solo fronte, scala 100% («dimensioni effettive», non «adatta alla pagina»). Le pagine 8 e 13-18 vanno <b>a colori</b>, le altre possono essere in bianco e nero. Se hai carta più spessa (100 g), usala: si vede meno in controluce.</li>
<li><b>Non guardare i fogli</b> mentre escono: prendili a faccia in giù. Ogni foglio da piegare ha in alto una fascia grigia con un'<b>etichetta</b>: guarda solo quella.</li>
<li><b>Piega ogni foglio in tre</b>, con le linee tratteggiate come guida:<br>
  ① porta il terzo in basso verso l'alto, sopra il terzo centrale (la stampa resta all'interno, vedi il retro bianco);<br>
  ② piega tutto il blocco così ottenuto <b>all'indietro</b>, dietro l'etichetta.<br>
  Davanti vedrai solo l'etichetta, dritta. Chiudi con un pezzetto di nastro.</li>
<li><b>Meglio ancora</b>: infila ogni foglio piegato in una busta da lettera (formato lungo) e copia l'etichetta sulla busta. Per i 6 personaggi usa 6 buste <b>identiche</b>, senza scritte o con la stessa scritta.</li>
</ol>
{diag}
<h3>Cosa c'è e dove va</h3>
<table class="score" style="font-size:9.5pt">
<tr><th>Pagine</th><th>Etichetta</th><th>Cosa farne</th></tr>
<tr><td>2–7</td><td>PERSONAGGIO (6 fogli uguali)</td><td>Piega, 6 buste identiche, mescola. Si pescano all'arrivo.</td></tr>
<tr><td>8–12</td><td>BUSTA Prologo · Atto 1 · Atto 2 · Atto 3 · Finale</td><td>Piega, chiudi. Le tieni tu (o al centro del tavolo) fino al momento indicato.</td></tr>
<tr><td>13–18</td><td>DOCUMENTO D1 … D6</td><td>Piega e metti nel «sacchetto del delitto» insieme agli oggetti. D3 e D4 vanno <b>dentro la scatola di latta</b>.</td></tr>
<tr><td>19–20</td><td>Materiale di gioco</td><td>Puoi guardarle. Ritaglia i 4 cartellini e attaccali con il nastro agli oggetti giusti; ritaglia le 6 schede di voto. La pagina 20 (verbale e tabellone) resta intera sul tavolo.</td></tr>
</table>
<p class="small" style="margin-top:5mm">Totale: 20 pagine. Se una pagina esce storta o tagliata, ristampa solo quella (senza guardarla).</p>
</div></section>"""

SLIP_ALEX = """<div class="slip"><b>BAITLY S.R.L. · LETTERA D'INTENTI</b><br>Le persone che firmano dichiarano il proprio interesse a investire in Baitly, l'app che prenota i rifugi con l'intelligenza artificiale, alle condizioni che verranno presentate il 7 gennaio 2027.<br><br>Firma 1: ______________________<br><br>Firma 2: ______________________<br><br>Firma 3: ______________________</div>"""

def page_personaggio(cid):
    name = C.NAMES[cid]; short = name.split()[0]
    slip = ""; bst = ""
    if cid == "alex":
        slip = SLIP_ALEX; bst = ' style="left:12mm;width:88mm"'
    content = f"""
<div class="pname">{e(name)}</div>
<div class="ptag">«{e(C.TAGLINES[cid])}»</div>
<div class="pw"><div class="l">Il tuo codice</div><div class="v">{e(C.CODES[cid])}</div></div>
<ol class="steps"><li>Apri l'app <b>Neve Rossa</b> sul tuo telefono e inserisci il codice.</li><li>Non mostrare questo foglio a nessuno. Tienilo in tasca: se il telefono si spegne, ti servirà di nuovo.</li><li>Ritaglia il badge qui sotto e attaccalo addosso con una spilla o con il nastro.</li></ol>
<div class="badge"{bst}><div class="hi">Ciao, sono</div><div class="nm">{e(short.upper())}</div></div>{slip}"""
    return fold_page("Neve Rossa", "PERSONAGGIO", "Pesca una busta a caso. Aprila in disparte.", "6 fogli identici · non aprire prima dell'estrazione", content)

def page_busta(kicker, title, sub, note, pwkey, body):
    content = f"""<div class="pw"><div class="l">Parola d'ordine</div><div class="v">{C.PASSWORDS[pwkey]}</div></div>{body}"""
    return fold_page(kicker, title, sub, note, content)

def pages_buste():
    out = []
    out.append(page_busta("Neve Rossa · busta", "PROLOGO", "Si apre all'APERITIVO", "Quando tutti hanno aperto la propria scheda e nascosto i propri oggetti", "prologo", """
<ol class="steps"><li>Ognuno apre l'app, capitolo <b>Prologo</b>, e inserisce la parola d'ordine.</li><li>Una persona tocca <b>Ad alta voce</b> e legge a tutti.</li><li>Ritagliate il cartello qui sotto: l'app vi dirà dove appenderlo.</li></ol>
<div class="crime"><div class="in"><div class="b">SCENA DEL CRIMINE</div><div style="font-size:16pt;font-weight:800">LA CANTINA</div>
<div style="font-size:10pt;margin-top:2mm">Qui, alle 19:40 del 30 dicembre 2026, è stato trovato Ludovico «Ludo» Zanardi.<br>Non toccare niente. I carabinieri arrivano all'alba.</div></div></div>"""))
    out.append(page_busta("Neve Rossa · busta", "ATTO 1", "Si apre quando arriva il PRIMO", "Non prima", "atto1", """
<ol class="steps"><li>App, capitolo <b>Atto 1</b>, parola d'ordine.</li><li>Una persona legge ad alta voce. Poi ognuno legge la propria parte privata.</li><li>Prima del secondo: perquisizione (7 minuti, zone indicate dall'app) e verbale.</li></ol>"""))
    out.append(page_busta("Neve Rossa · busta", "ATTO 2", "Si apre quando arriva il SECONDO", "Non prima", "atto2", """
<ol class="steps"><li>App, capitolo <b>Atto 2</b>, parola d'ordine.</li><li>Una persona legge ad alta voce. Poi ognuno legge la propria parte privata.</li><li>Prima del dolce: perquisizione e verbale.</li></ol>"""))
    out.append(page_busta("Neve Rossa · busta", "ATTO 3", "Si apre quando arriva il DOLCE", "Non prima", "atto3", """
<ol class="steps"><li>App, capitolo <b>Atto 3</b>, parola d'ordine.</li><li>Una persona legge ad alta voce. Si sblocca il telefono e si legge a tutti. <b>Solo dopo</b> ognuno legge la propria parte privata.</li><li>Poi: perquisizione (4 minuti), verbale, un minuto di arringa a testa, voto sulle schede.</li></ol>"""))
    out.append(page_busta("Neve Rossa · busta", "FINALE", "Si apre SOLO DOPO IL VOTO", "Prima di aprirla leggete le schede ad alta voce e contate i voti", "finale", """
<ol class="steps"><li>App, capitolo <b>Rivelazione</b>, parola d'ordine.</li><li>Una persona preme il pulsante e legge a tutti.</li><li>Conteggio dei punti sul tabellone (ultima pagina del materiale).</li></ol>"""))
    return out

# ---------------------------------------------------------------------------
def doc_page(code, sub, note, content):
    return fold_page("Neve Rossa · documento", code, sub, note, content)

def lettera(m):
    return m.group(1) + mano(m.group(2), len(m.group(2)), .8) + "</div>"

def a_mano(pagina):
    """Applica mano() al testo delle lettere e del quaderno di Ludo (non alle etichette)."""
    pagina = re.sub(r'(<div class="letter [^>]*><div class="who"[^>]*>[^<]*</div>)(.*?)</div>', lettera, pagina, flags=re.S)
    pagina = re.sub(r'(<div class="notebook">)(.*?)</div>', lettera, pagina, flags=re.S)
    return re.sub(r'(<div class="scribble">)(.*?)</div>', lettera, pagina, flags=re.S)

def pages_documenti():
    return [a_mano(p) for p in _pages_documenti()]

def _pages_documenti():
    out = []
    # D1 biglietto frigo
    out.append(doc_page("D1", "Si apre dall'ATTO 1", "Non aprire prima dell'Atto 1. Se lo trovi prima, rimettilo dov'era.", f"""
<div class="fridge"><img src="immagini/frigo.jpg"><div class="pt"><div>{mano("Il latte d'avena nel frigo è MIO.<br>Non è una richiesta,<br>è un'informazione.<br>Grazie. " + SUN, 11)}</div></div></div>
<p class="note" style="text-align:center;margin-top:5mm">Biglietto trovato in cucina. Scritto a penna, inchiostro verde. Niente firma: al suo posto, un piccolo sole disegnato.</p>"""))
    # D2 scontrino
    righe = [("TORTA DELLA NONNA SURG. 900G", "4,99")] * 4 + [("ZUCCHERO A VELO 250G", "0,79")] * 3 + [("PINOLI \"SCELTA PREMIUM\" 100G", "3,49")]
    r = "".join(f'<div class="r"><span>{e(a)}</span><span>{b}</span></div>' for a, b in righe)
    out.append(doc_page("D2", "Si apre dall'ATTO 1", "Non aprire prima dell'Atto 1. Se lo trovi prima, rimettilo dov'era.", f"""
<div style="display:flex;gap:8mm;align-items:flex-start;justify-content:center">
<div class="receipt"><div class="c"><b>MEGASCONTO</b><br>discount alimentare<br>Via dei Mille 12 · Bergamo<br>P.IVA 01234567890</div><hr>
<div class="r"><span>29/12/2026 07:42</span><span>CASSA 3</span></div><hr>{r}<hr>
<div class="r"><b>TOTALE EURO</b><b>25,82</b></div><div class="r"><span>CONTANTI</span><span>30,00</span></div><div class="r"><span>RESTO</span><span>4,18</span></div><hr>
<div class="c">CARTA FEDELTÀ: BONETTI V.<br>Punti 2026: 18.420<br>Livello: CLIENTE PLATINO ★<br>Grazie per la fedeltà!<br>«Il vero lusso è risparmiare»</div></div>
<div style="width:60mm"><div class="scribble">trovato nel cestino sul retro di Dolce Vale<br>puntata: «Dolce Vita?»<br>L.</div>
<p class="note">Scontrino trovato in cucina. Sul retro, una scritta a penna blu.</p></div></div>"""))
    # D3 lettere (Alex, Dani, Vale)
    out.append(doc_page("D3", "Si apre dall'ATTO 2", "Sta dentro la scatola di latta. Si apre quando la scatola viene trovata.", """
<div class="capsule-h">Capsula del tempo · Banda della Baita · 30/12/2016</div>
<div class="letters">
<div class="letter lt-alex"><div class="who">lettera · Alex</div>30/12/2016<br>Alex del futuro, ciao. La cosa che non ho mai detto a nessuno: il mio record a Flappy Bird non è 312. È 9. NOVE. Lo screenshot l'ho preso dal telefono di mio cugino Ivano.<br>Altra cosa: fra dieci anni voglio fare i milioni senza fare niente. Se ce l'hai fatta, chiamami. Se no, chiama Ivano.<br>(la penna verde non è mia, la sto rubando a qualcuno ahah)</div>
<div class="letter lt-dani"><div class="who" style="text-transform:uppercase">lettera · Dani</div>30-12-2016. LA COSA CHE NON HO MAI DETTO A NESSUNO: IL VASO CINESE DI NONNA PINA, QUELLO NELL'INGRESSO, L'HO ROTTO IO CON UNA PALLONATA AD AGOSTO. HO DATO LA COLPA AL GATTO, BRONTOLO. BRONTOLO, PERDONAMI.<br>P.S. DA GRANDE STUDIERÒ MEDICINA E MANGERÒ SANO. SECONDO ME NO.<br>— DANI</div>
<div class="letter lt-vale" style="grid-column:1 / span 2"><div class="who">lettera · Vale</div>30 dicembre 2016 ✿ La cosa che non ho mai detto a nessuno: in gita a Barcellona il prof. Vianello non ha «perso» il portafoglio. L'ho trovato io sul pullman e con i suoi soldi ho comprato quattordici churros. Poi l'ho rimesso nella sua giacca. Ogni volta che vedo un churro mi sento in colpa.<br>Da grande aprirò una pasticceria e farò tutto con le mie mani. TUTTO. Giuro. — Vale ✿</div>
</div>
<p class="note">Lettere trovate nella capsula, ognuna nella sua busta bianca con il nome. Continua nel foglio D4.</p>"""))
    # D4 lettere (Fede, Ludo) + busta verde
    words = ["baita", "slitta", "fiocco", "mirtillo", "stufa", "cometa", "abete", "rifugio", "cioccolata", "scintilla", "lanterna", "polenta"]
    seed = "".join('<div>%s</div>' % mano('%d%s %s' % (i + 1, SUN, w), 40 + i) for i, w in enumerate(words))
    out.append(doc_page("D4", "Si apre dall'ATTO 2", "Sta dentro la scatola di latta. Si apre quando la scatola viene trovata.", f"""
<div class="capsule-h">Capsula del tempo · Banda della Baita · 30/12/2016</div>
<div class="letters">
<div class="letter lt-fede"><div class="who">lettera · Fede</div>30/12/16 — Ok. Confesso. Non so frenare con gli sci. So scendere, ma frenare no. Ogni volta mi butto per terra e dico che è «una tecnica di arresto avanzata». Ci cascano tutti.<br>Da grande insegnerò sci, così nessuno scoprirà mai la verità. — Fede ⛷</div>
<div class="letter lt-ludo"><div class="who">lettera · Ludo</div>30/12/2016 — Io, Ludo, custode della capsula. Fra dieci anni saremo famosi, ricchi, o almeno simpatici. Il Fondo della Banda: 700 euro in Bitcoin, idea mia (ridete, ridete). Le dodici parole sono nella busta verde: le ha scritte chi ha la calligrafia più bella, quindi non io. Nessuno le tocchi fino al 2026!<br>La cosa che non ho mai detto a nessuno: la canzone di stasera, «Neve a dicembre», l'ho scritta quest'estate, la notte del 14 agosto, sul balcone di questa baita, per una persona di questa stanza. Non dirò mai per chi. — Ludo</div>
</div>
<div class="green-env" style="margin-top:5mm"><div class="top">FONDO DELLA BANDA {SUN} NON APRIRE FINO AL 30/12/2026</div>
<div style="font-size:8pt;opacity:.9">indirizzo pubblico: 1BnDa7xQe4LmZ2pK9wR3tYv8sHcJ6uF5zK</div>
<div class="seed">{seed}</div></div>
<p class="note">Busta verde trovata nella capsula, con dentro un cartoncino: dodici parole scritte a penna verde, un piccolo sole accanto a ogni numero.</p>"""))
    # D5 cartellina: scaletta + lettera di Gabri
    out.append(doc_page("D5", "Si apre dall'ATTO 3", "Non aprire prima dell'Atto 3. Se lo trovi prima, rimettilo dov'era.", """
<div style="display:grid;grid-template-columns:1.35fr 1fr;gap:5mm">
<div class="notebook"><b>SCALETTA DIRETTA – MEZZANOTTE</b><br>Scheletri, puntata speciale: la Banda della Baita<br>
0) intro: baita, neve, capsula. Sottofondo: «Neve a dicembre» (ahah)<br>
1) ALEX: chi c'è davvero dietro il bot?<br>
2) VALE: lo scontrino!!<br>
3) DANI: porchetta-gate<br>
4) FEDE: bolletta di febbraio?!<br>
5) GABRI: la canzone (lettera presa)<br>
6) FINALE: la busta verde e il FONDO.<br>&nbsp;&nbsp;&nbsp;ultima possibilità alle 18:45, se no in diretta<br>
chiusura: salutare mamma, ringraziare lo sponsor (materassi)</div>
<div class="letter lt-gabri"><div class="who">lettera · Gabri</div>30.12.2016 ♡ La cosa che non ho mai detto a nessuno: stasera Ludo ha suonato una canzone sua, «Neve a dicembre», ed è la cosa più bella che abbia mai sentito. Mentre tutti cantavano l'ho ricopiata sul diario, parola per parola.<br><i>«Neve a dicembre, cadi piano, / che domani non c'è, / tieni il tempo nella mano / come un fiocco su di te»</i><br>Un giorno la canterò io, su un palco vero, e Ludo non se lo ricorderà nemmeno. Scusa Ludo. Pentimento: zero. ♡ Gabri</div>
</div>
<p class="note">Cartellina trovata nella camera di Ludo: dentro, un foglio di quaderno scritto da Ludo e una lettera del 2016 nella sua busta bianca.</p>"""))
    # D6 frammento bruciato: il testo continua sotto la bruciatura, che lo taglia davvero
    righe = ["La cosa che non ho mai detto a nessuno. Mentre Ludo dettava",
             "ridendo e tutti ballavano, le dodici parole le scrivevo io,",
             "con la penna buona. Prima di chiudere la busta verde",
             "le ho fotografate. Di nascosto. Non so nemmeno perch\u00e9.",
             "Forse per paura di dimenticarle. O forse perch\u00e9 se tra dieci",
             "anni il Fondo varr\u00e0 tanto e io avr\u00f2 bisogno di soldi,",
             "qualcuno potrebbe anche prenderli senza dirlo.",
             "Scherzo. Tanto nessuno lo sapr\u00e0 mai. Ciao, " + SUN]
    out.append(doc_page("D6", "Si apre dall'ATTO 3", "Non aprire prima dell'Atto 3. Se lo trovi prima, rimettilo dov'era.", f"""
<div class="burnphoto"><div class="bt">{"<br>".join(mano(r, 60 + n, .6) for n, r in enumerate(righe))}</div><img src="immagini/bruciatura.png"></div>
<p class="note" style="text-align:center">Recuperato dalla stufa del salotto, dietro la griglia. Inchiostro verde.</p>"""))
    return out

# ---------------------------------------------------------------------------
def ballots_html():
    b = ""
    for i in range(6):
        b += """<div class="ballot"><b>SCHEDA DI VOTO</b><div class="small">Il mio personaggio:</div><div class="ln"></div>
<div class="small">Chi è colpevole (+3). Se sei tu: la persona che cerchi di far accusare.</div><div class="ln"></div><div class="small">Movente (+2):</div><div class="ln"></div>
<div class="small">Tre prove (+1 l'una): oggetti, orari, testimoni.</div><div class="ln"></div><div class="ln"></div><div class="small">Sul retro: le risposte richieste dalle missioni.</div></div>"""
    return b

def verbale_tabellone_page(titolo):
    nomi = [C.NAMES[c].split()[0] for c in C.ORDER_BASE]
    head = "".join(f"<th>{e(n)}</th>" for n in nomi)
    vrows = "".join(f"<tr><td>{a}</td>" + "".join("<td style='height:13mm'></td>" for _ in nomi) + "<td></td></tr>" for a in ("Prologo", "Atto 1", "Atto 2", "Atto 3"))
    rows = "".join(f"<tr><td>{e(C.NAMES[c])}</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>" for c in C.ORDER_BASE)
    return f"""<section class="page"><div class="free" style="padding:9mm 11mm">
<h1 style="font-size:15pt">{titolo}</h1>
<h3 style="margin:1mm 0">Verbale per i carabinieri</h3>
<p class="small">Alla fine di ogni capitolo, prima della portata successiva: al tre ognuno indica con il dito la persona che sospetta di più. Nella riga del capitolo si scrive, sotto il nome di ciascuno, chi ha indicato. Nell'ultima colonna il nome più indicato (a pari merito, tutti). Il foglio resta sul tavolo: alla fine serve per i punti.</p>
<table class="score" style="font-size:9pt"><tr><th style="width:18mm">Capitolo</th>{head}<th>A verbale</th></tr>{vrows}</table>
<h3 style="margin:5mm 0 1mm">Tabellone dei punti</h3>
<table class="score" style="font-size:9.5pt"><tr><th>Personaggio</th><th>Colpevole<br>(+3)</th><th>Movente<br>(+2)</th><th>Prove<br>(max +3)</th><th>Fiuto, Atti 1 e 2<br>(max +2)</th><th>Missioni</th><th>Totale</th></tr>{rows}</table>
<ul class="steps" style="margin-top:3mm;font-size:9.5pt">
<li><b>Scheda di voto</b>: confrontata con la Rivelazione. Chi è colpevole non prende punti dalla scheda: conta solo per la sua missione.</li>
<li><b>Fiuto</b>: un punto per l'Atto 1 e uno per l'Atto 2, se nel verbale hai indicato la persona colpevole.</li>
<li><b>Missioni</b>: ognuno legge le proprie e dichiara quali ha completato; si applica il criterio scritto nella missione.</li>
<li><b>Reperti presi dal tavolo</b>: valgono solo se nessuno ha detto subito «ti ho visto». Durante perquisizioni e voto i reperti stanno nella ciotola e non si toccano.</li>
<li><b>Parità</b>: vince chi aveva indicato la persona colpevole già nel Prologo; poi ex aequo.</li>
</ul>
</div></section>"""

def pages_materiale():
    tags = {
        "O1": "la ciabatta multipresa", "O2": "la scatola di latta",
        "O3": "il mazzo di chiavi", "O4": "la vaschetta vuota",
    }
    t = "".join(f'<div class="tag"><b>REPERTO {k}</b>, da attaccare a: {v}<br><span class="c">{C.REPERTI_CODES[k]}</span><br>Si legge nell&#39;app, sezione Reperti, <b>dall&#39;Atto {C.REPERTI_ATTO[k]}</b>. Non inserire il codice di un oggetto che hai nascosto tu.</div>' for k, v in tags.items())
    p19 = f"""<section class="page"><div class="free" style="padding:10mm 12mm">
<h1 style="font-size:16pt">Materiale di gioco 1/2 <span class="small">(senza spoiler: puoi guardarlo e ritagliarlo)</span></h1>
<p class="small">Cartellini: ritagliali e attaccali con il nastro all'oggetto indicato. Schede di voto: una a testa, si compilano dopo il dolce.</p>
<div class="tags">{t}</div><div class="ballots">{ballots_html()}</div></div></section>"""
    return [p19, verbale_tabellone_page("Materiale di gioco 2/2")]

def build():
    pages = [page_istruzioni()]
    pages += [page_personaggio(c) for c in C.ORDER]
    pages += pages_buste()
    pages += pages_documenti()
    pages += pages_materiale()
    return f"""<!doctype html><html lang="it"><head><meta charset="utf-8"><title>Neve Rossa - stampe</title><style>{CSS}</style></head><body>{''.join(pages)}</body></html>""", len(pages)
