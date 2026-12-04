# -*- coding: utf-8 -*-
"""Strumento di regia: rende in markdown leggibile i testi reali del gioco (contenuto.py)
e i documenti stampati (trascritti da stampe.py). Uso: python strumenti.py <chiave>"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))
import contenuto as C

def render(t):
    t = t.strip("\n")
    t = re.sub(r'<div class="box warn"[^>]*><b>(.*?)</b></div>', r'> **[Riquadro rosso, grande]** **\1**', t)
    def phone(m):
        inner = m.group(1).replace("<b>", "**").replace("</b>", "**")
        lines = inner.split("<br>")
        return "```\n" + "\n".join(lines) + "\n```"
    t = re.sub(r'<div class="phone">(.*?)</div>', phone, t, flags=re.S)
    t = re.sub(r'<div data-w="pin" data-label="(.*?)"></div>',
               r'[Riquadro interattivo: «\1». Campo da 6 cifre e pulsante «Sblocca». Dopo 3 errori: «PIN errato 3 volte: bloccato per 2 minuti.»]', t)
    t = re.sub(r'<div data-w="reveal"></div>', r'[Pulsante rosso: «Voti letti: mostra la soluzione»]', t)
    t = re.sub(r'<p class="big">(.*?)</p>', lambda m: "**" + m.group(1).replace("<br>", " ") + "**", t)
    out = []
    for block in re.split(r"\n\s*\n", t):
        b = block.strip("\n")
        if b[:3] in ("!! ", "!w ", "!g "):
            lab = {"!! ": "[Riquadro verde]", "!w ": "[Riquadro rosso]", "!g ": "[Riquadro oro]"}[b[:3]]
            lines = [b.split("\n")[0][3:]] + b.split("\n")[1:]
            out.append("\n".join(["> " + lab] + ["> " + l for l in lines]))
        else:
            out.append(b)
    return "\n\n".join(out)

SUN = "☀"
HALF = "◐(mezzo sole)"

SHEET_STEPS = """1. Apri l'app **Neve Rossa** sul tuo telefono e inserisci il codice.
2. Non mostrare questo foglio a nessuno. Tienilo in tasca: se il telefono si spegne, ti servirà di nuovo.
3. Ritaglia il badge qui sotto e attaccalo addosso con una spilla o con il nastro."""

SLIP_ALEX = """In basso a destra, un riquadro tratteggiato da ritagliare:
> **BAITLY S.R.L. · LETTERA D'INTENTI**
> Le persone che firmano dichiarano il proprio interesse a investire in Baitly, l'app che prenota i rifugi con l'intelligenza artificiale, alle condizioni che verranno presentate il 7 gennaio 2027.
> Firma 1: ______________________
> Firma 2: ______________________
> Firma 3: ______________________"""

def sheet(c):
    name = C.NAMES[c]; short = name.split()[0].upper()
    s = f"""**Foglio PERSONAGGIO (stampato, piegato in tre, nella busta che hai pescato)**

Etichetta esterna: «Neve Rossa · PERSONAGGIO · Pesca una busta a caso. Aprila in disparte.»
In cima all'interno: «⚠ stop · se stai piegando, non leggere oltre questa riga ⚠»

# {name}
*«{C.TAGLINES[c]}»*

**IL TUO CODICE: {C.CODES[c]}**

{SHEET_STEPS}

Badge da ritagliare: «CIAO, SONO — **{short}**»"""
    if c == "alex":
        s += "\n\n" + SLIP_ALEX
    return s

BUSTE = {
 "prologo": """**Busta PROLOGO** (etichetta: «Si apre all'APERITIVO — Quando tutti hanno aperto la propria scheda e nascosto i propri oggetti»)

PAROLA D'ORDINE: **TORMENTA**

1. Ognuno apre l'app, capitolo **Prologo**, e inserisce la parola d'ordine.
2. Una persona tocca **Ad alta voce** e legge a tutti.
3. Ritagliate il cartello qui sotto: l'app vi dirà dove appenderlo.

Cartello a strisce gialle e nere: **SCENA DEL CRIMINE — LA CANTINA** — «Qui, alle 19:40 del 30 dicembre 2026, è stato trovato Ludovico «Ludo» Zanardi. Non toccare niente. I carabinieri arrivano all'alba.»""",
 "atto1": """**Busta ATTO 1** (etichetta: «Si apre quando arriva il PRIMO — Non prima»)

PAROLA D'ORDINE: **VALANGA**

1. App, capitolo **Atto 1**, parola d'ordine.
2. Una persona legge ad alta voce. Poi ognuno legge la propria parte privata.
3. Prima del secondo: perquisizione (7 minuti, zone indicate dall'app) e verbale.""",
 "atto2": """**Busta ATTO 2** (etichetta: «Si apre quando arriva il SECONDO — Non prima»)

PAROLA D'ORDINE: **SCHELETRI**

1. App, capitolo **Atto 2**, parola d'ordine.
2. Una persona legge ad alta voce. Poi ognuno legge la propria parte privata.
3. Prima del dolce: perquisizione e verbale.""",
 "atto3": """**Busta ATTO 3** (etichetta: «Si apre quando arriva il DOLCE — Non prima»)

PAROLA D'ORDINE: **MEZZANOTTE**

1. App, capitolo **Atto 3**, parola d'ordine.
2. Una persona legge ad alta voce. Poi ognuno legge la propria parte privata.
3. Poi: perquisizione, verbale, un minuto di arringa a testa, voto sulle schede.""",
 "finale": """**Busta FINALE** (etichetta: «Si apre SOLO DOPO IL VOTO — Quando tutte le schede di voto sono nella ciotola»)

PAROLA D'ORDINE: **DISGELO**

1. App, capitolo **Rivelazione**, parola d'ordine.
2. Leggete ad alta voce le schede di voto e contate i voti.
3. Una persona preme il pulsante e legge a tutti.
4. Conteggio dei punti sul tabellone (ultima pagina del materiale).""",
}

DOCS = {
 "D1": f"""**DOCUMENTO D1** (foglio piegato, etichetta «Si apre dall'ATTO 1»)

Disegno di un post-it giallo, leggermente storto. Scrittura a mano, corsiva, **inchiostro verde**:

> Il latte d'avena nel frigo è MIO.
> Non è una richiesta,
> è un'informazione.
> Grazie e namasté {SUN} *(un piccolo sole disegnato, cerchio con otto raggi)*

Nota stampata sotto: *«Biglietto trovato in cucina. Scritto a penna, inchiostro verde. Niente firma: al suo posto, un piccolo sole disegnato.»*""",
 "D2": """**DOCUMENTO D2** (foglio piegato, etichetta «Si apre dall'ATTO 1»)

Uno scontrino stampato:
```
            MEGASCONTO
        discount alimentare
     Via dei Mille 12 · Bergamo
        P.IVA 01234567890
------------------------------------
29/12/2026 07:42            CASSA 3
------------------------------------
TORTA DELLA NONNA SURG. 900G   4,99
TORTA DELLA NONNA SURG. 900G   4,99
TORTA DELLA NONNA SURG. 900G   4,99
TORTA DELLA NONNA SURG. 900G   4,99
ZUCCHERO A VELO 250G           0,79
ZUCCHERO A VELO 250G           0,79
ZUCCHERO A VELO 250G           0,79
PINOLI "SCELTA PREMIUM" 100G   3,49
------------------------------------
TOTALE EURO                   25,82
CONTANTI                      30,00
RESTO                          4,18
------------------------------------
     CARTA FEDELTÀ: BONETTI V.
        Punti 2026: 18.420
     Livello: CLIENTE PLATINO ★
       Grazie per la fedeltà!
   «Il vero lusso è risparmiare»
```
Accanto, scritta a mano in corsivo, **penna blu**, un po' storta: *«trovato nel cestino sul retro di Dolce Vale — puntata: "Dolce Vita?" — L.»*

Nota stampata: *«Scontrino trovato in cucina. Sul retro, una scritta a penna blu.»*""",
 "D3": """**DOCUMENTO D3** (foglio piegato, etichetta «Va DENTRO la scatola di latta — Si apre quando la scatola viene trovata (ATTO 2)»)

Intestazione: CAPSULA DEL TEMPO · BANDA DELLA BAITA · 30/12/2016

**Lettera · Alex** (scrittura a mano, tondeggiante, **inchiostro verde**, un po' inclinata):
> 30/12/2016
> Alex del futuro, ciao. La cosa che non ho mai detto a nessuno: il mio record a Flappy Bird non è 312. È 9. NOVE. Lo screenshot l'ho preso dal telefono di mio cugino Ivano.
> Altra cosa: fra dieci anni voglio fare i milioni senza fare niente. Se ce l'hai fatta, chiamami. Se no, chiama Ivano.
> (la penna verde non è mia, la sto rubando a qualcuno ahah)

**Lettera · Dani** (tutto in STAMPATELLO, **grigio, a matita**):
> 30-12-2016. LA COSA CHE NON HO MAI DETTO A NESSUNO: IL VASO CINESE DI NONNA PINA, QUELLO NELL'INGRESSO, L'HO ROTTO IO CON UNA PALLONATA AD AGOSTO. HO DATO LA COLPA AL GATTO, BRONTOLO. BRONTOLO, PERDONAMI.
> P.S. DA GRANDE STUDIERÒ MEDICINA E MANGERÒ SANO. SECONDO ME NO.
> — DANI

**Lettera · Vale** (scrittura a mano arrotondata, **inchiostro viola**, con fiorellini ✿):
> 30 dicembre 2016 ✿ La cosa che non ho mai detto a nessuno: in gita a Barcellona il prof. Vianello non ha «perso» il portafoglio. L'ho trovato io sul pullman e con i suoi soldi ho comprato quattordici churros. Poi l'ho rimesso nella sua giacca. Ogni volta che vedo un churro mi sento in colpa.
> Da grande aprirò una pasticceria e farò tutto con le mie mani. TUTTO. Giuro. — Vale ✿

Nota stampata: *«Lettere trovate nella capsula, ognuna nella sua busta bianca con il nome. Continua nel foglio D4.»*""",
 "D4": f"""**DOCUMENTO D4** (foglio piegato, etichetta «Va DENTRO la scatola di latta — Si apre quando la scatola viene trovata (ATTO 2)»)

Intestazione: CAPSULA DEL TEMPO · BANDA DELLA BAITA · 30/12/2016

**Lettera · Fede** (scrittura a mano, **inchiostro nero**):
> 30/12/16 — Ok. Confesso. Non so frenare con gli sci. So scendere, ma frenare no. Ogni volta mi butto per terra e dico che è «una tecnica di arresto avanzata». Ci cascano tutti.
> Da grande insegnerò sci, così nessuno scoprirà mai la verità. — Fede ⛷

**Lettera · Ludo** (corsivo fitto, **inchiostro nero**):
> 30/12/2016 — Io, Ludo, custode della capsula. Fra dieci anni saremo famosi, ricchi, o almeno simpatici. Il Fondo della Banda: 700 euro in Bitcoin, idea mia (ridete, ridete). Le dodici parole sono nella busta verde: le ha scritte chi ha la calligrafia più bella, quindi non io. Nessuno le tocchi fino al 2026!
> La cosa che non ho mai detto a nessuno: la canzone di stasera l'ho scritta per una persona di questa stanza. Non dirò mai per chi. — Ludo

**Busta verde** (disegno di una busta verde scuro). Sopra, a mano: «FONDO DELLA BANDA {SUN} NON APRIRE FINO AL 30/12/2026». In piccolo: «indirizzo pubblico: 1BnDa7xQe4LmZ2pK9wR3tYv8sHcJ6uF5zK».
Dentro, un cartoncino chiaro, scrittura a mano, **inchiostro verde**, tre colonne:
> 1{SUN} baita · 2{SUN} slitta · 3{SUN} fiocco · 4{SUN} mirtillo · 5{SUN} stufa · 6{SUN} cometa · 7{SUN} abete · 8{SUN} rifugio · 9{SUN} cioccolata · 10{SUN} scintilla · 11{SUN} lanterna · 12{SUN} polenta
*(accanto a ogni numero un piccolo sole disegnato, cerchio con otto raggi)*

Nota stampata: *«Busta verde trovata nella capsula, con dentro un cartoncino: dodici parole scritte a penna verde, un piccolo sole accanto a ogni numero.»*""",
 "D5": """**DOCUMENTO D5** (foglio piegato, etichetta «Si apre dall'ATTO 3»)

A sinistra, un foglio di quaderno a righe con margine rosso, corsivo **nero**:
> **SCALETTA DIRETTA – MEZZANOTTE**
> Scheletri, puntata speciale: la Banda della Baita
> 0) intro: baita, neve, capsula. Sottofondo: «Neve a dicembre» (ahah)
> 1) ALEX: chi c'è davvero dietro il bot? (sentire il cugino Ivano)
> 2) VALE: lo scontrino!! Torta della Nonna = MegaSconto, 4,99
> 3) DANI: porchetta-gate + «tofu affumicato» in frigo?
> 4) FEDE: chi dorme in baita a febbraio? (sacco a pelo in cantina)
> 5) GABRI: «Neve a dicembre», chi l'ha scritta? (lettera presa)
> 6) FINALE: la busta verde ☀ e il FONDO.
>    ultima possibilità alle 18:45, se no in diretta
> chiusura: «Dieci anni dopo, siamo ancora una banda?»

A destra, **Lettera · Gabri** (corsivo elegante, **inchiostro rosa-magenta**, con cuoricini ♡):
> 30.12.2016 ♡ La cosa che non ho mai detto a nessuno: stasera Ludo ha suonato una canzone sua, «Neve a dicembre», ed è la cosa più bella che abbia mai sentito. Mentre tutti cantavano l'ho ricopiata sul diario, parola per parola.
> *«Neve a dicembre, cadi piano, / che domani non c'è, / tieni il tempo nella mano / come un fiocco su di te»*
> Un giorno la canterò io, su un palco vero, e Ludo non se lo ricorderà nemmeno. Scusa Ludo. Pentimento: zero. ♡ Gabri

Nota stampata: *«Cartellina trovata nella camera di Ludo: dentro, un foglio di quaderno scritto da Ludo e una lettera del 2016 nella sua busta bianca.»*""",
 "D6": f"""**DOCUMENTO D6** (foglio piegato, etichetta «Si apre dall'ATTO 3»)

Disegno di un pezzo di carta bruciacchiato, bordi anneriti e irregolari. Scrittura a mano, **inchiostro verde**, a tratti sbiadita:
> […] …sa che non ho mai detto a nessuno. Mentre Ludo dettava le dodici parole e tutti ballavano, io le scrivevo […]
> […] e prima di chiudere la busta verde ho fatto una foto. Di nascosto. Non so nemmeno perché. Forse per […]
> […] se tra dieci anni il Fondo varrà tanto, e io avrò bisogno […]
> […] nessuno lo saprà mai. {HALF} […bruciato…]

Nota stampata: *«Questo foglio rappresenta un frammento di carta recuperato con l'attizzatoio nella cenere della stufa del salotto, dietro la griglia, mezzo bruciato. Inchiostro verde.»*""",
}

LABELS = {
 "D1": "foglio piegato in tre chiuso con nastro; etichetta: «Neve Rossa · documento — D1 — Si apre dall'ATTO 1 — Va nel sacchetto del delitto · non aprire»",
 "D2": "foglio piegato in tre chiuso con nastro; etichetta: «Neve Rossa · documento — D2 — Si apre dall'ATTO 1 — Va nel sacchetto del delitto · non aprire»",
 "D3": "foglio piegato; etichetta: «D3 — Va DENTRO la scatola di latta — Si apre quando la scatola viene trovata (ATTO 2) · non aprire»",
 "D4": "foglio piegato; etichetta: «D4 — Va DENTRO la scatola di latta — Si apre quando la scatola viene trovata (ATTO 2) · non aprire»",
 "D5": "foglio piegato in tre chiuso con nastro; etichetta: «Neve Rossa · documento — D5 — Si apre dall'ATTO 3 — Va nel sacchetto del delitto · non aprire»",
 "D6": "foglio piegato in tre chiuso con nastro; etichetta: «Neve Rossa · documento — D6 — Si apre dall'ATTO 3 — Va nel sacchetto del delitto · non aprire»",
}

TAGS = {"O1": "la ciabatta multipresa", "O2": "la scatola di latta", "O3": "il mazzo di chiavi", "O4": "la vaschetta vuota"}
def tag(o):
    return f"cartellino attaccato con il nastro: «REPERTO {o}, da attaccare a: {TAGS[o]} — **{C.REPERTI_CODES[o]}** — Chi trova questo oggetto inserisce il codice nell'app, sezione Reperti.»"

MATERIALE = """**Materiale sul tavolo (pagine 19-20, senza spoiler)**

*Scheda di voto* (una a testa, ritagliata):
> SCHEDA DI VOTO — Il mio personaggio: ____ — Chi è colpevole (+3): ____ — Movente (+2): ____ — Come è andata o una prova (+1): ____ — Sul retro: le risposte richieste dalle missioni.

*Verbale per i carabinieri* (foglio intero sul tavolo): «Si compila alla fine di ogni capitolo, prima della portata successiva. Al tre ognuno indica con il dito la persona che sospetta di più. Va a verbale il nome con più indicazioni; in caso di pareggio, tutti i nomi a pari merito. Questo foglio resta sul tavolo e serve per il conteggio delle missioni.»
Tabella: Capitolo (Prologo / Atto 1 / Atto 2 / Atto 3) · Persona più sospettata · Motivo, in una riga.

*Tabellone dei punti*: righe Alex Ruggeri, Dani Ferrante, Gabri Lanza, Sasha Moretti, Vale Bonetti, Fede Carraro; colonne Colpevole (+3), Movente (+2), Come (+1), Missioni, Totale.
- Colpevole, movente, come: dalla scheda di voto, confrontata con la Rivelazione.
- Missioni: ognuno legge le proprie dall'app (parte privata del Prologo) e dichiara quali ha completato. Si applica il criterio di verifica scritto nella missione: verbale, schede di voto, oggetti mostrati, conferma della persona coinvolta.
- Un reperto preso dal tavolo vale solo se nessuno ha detto subito «ti ho visto»."""

def get(key):
    if key == "rules": return render(C.RULES)
    if key == "howto": return render(C.HOWTO)
    if key.startswith("base_"): return render(C.BASE[key[5:]])
    if key.startswith("sheet_"): return sheet(key[6:])
    if key.startswith("busta_"): return BUSTE[key[6:]]
    if key.startswith("doc_"): return DOCS[key[4:]]
    if key.startswith("rep_"):
        r = C.REPERTI[key[4:]]; return "**" + r["title"] + "**\n\n" + render(r["html"])
    if key == "phone": return render(C.PHONE)
    if key == "materiale": return MATERIALE
    shared = {"prologo": C.PROLOGO_SHARED, "atto1": C.ATTO1_SHARED, "atto2": C.ATTO2_SHARED,
              "atto3": C.ATTO3_SHARED, "finale": C.FINALE_SHARED, "reveal": C.FINALE_REVEAL}
    if key.endswith("_shared") or key == "reveal":
        return render(shared[key.replace("_shared", "")])
    if key.startswith("priv_"):
        _, ch, c = key.split("_"); return render(C.PRIV[ch][c])
    raise KeyError(key)

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for k in sys.argv[1:]:
        print(get(k)); print()
