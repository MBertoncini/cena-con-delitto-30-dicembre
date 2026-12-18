# -*- coding: utf-8 -*-
"""
NEVE ROSSA - contenuti di gioco IN CHIARO (SPOILER TOTALE).
Markup leggero (convertito da genera.py):
  # Titolo -> h2      ## Sottotitolo -> h3      - voce -> elenco      > citazione
  !! box verde       !w box rosso              !g box oro            ---  riga
  **grassetto**  *corsivo*      righe che iniziano con <  -> HTML grezzo
Versione 3 (correzioni dopo la simulazione): vedi changelog-correzioni.md
"""

TITLE = "Neve Rossa"
SUBTITLE = "Un delitto in baita, 30 dicembre 2026"

CODES = {
    "alex":  "LARICE-27",
    "dani":  "GENZIANA-64",
    "gabri": "CIASPOLA-19",
    "sasha": "PIUMINO-58",
    "vale":  "SLITTINO-33",
    "fede":  "SCARPONE-72",
}
PASSWORDS = {
    "prologo": "TORMENTA",
    "atto1":   "VALANGA",
    "atto2":   "SCHELETRI",
    "atto3":   "MEZZANOTTE",
    "finale":  "DISGELO",
}
PIN = "140816"
REPERTI_CODES = {"O1": "MARMOTTA", "O2": "STAMBECCO", "O3": "CAMOSCIO", "O4": "ERMELLINO"}
REPERTI_ATTO = {"O1": 1, "O2": 2, "O3": 2, "O4": 2}

ORDER = ["alex", "dani", "gabri", "sasha", "vale", "fede"]
ORDER_BASE = list(ORDER)
NAMES = {
    "alex": "Alex Ruggeri", "dani": "Dani Ferrante", "gabri": "Gabri Lanza",
    "sasha": "Sasha Moretti", "vale": "Vale Bonetti", "fede": "Fede Carraro",
}
TAGLINES = {
    "alex": "Una startup, un'app con l'IA e un incontro con gli investitori il 7 gennaio.",
    "dani": "Anestesia a Padova, ricette vegetali su Instagram.",
    "gabri": "Video su Instagram, una canzone in classifica.",
    "sasha": "Uno studio di yoga a Milano e molta calma.",
    "vale": "Una pasticceria in Città Alta e una torta premiata.",
    "fede": "Insegna sci in valle, volontariato nel Soccorso Alpino.",
}

# ---------------------------------------------------------------------------
# PAGINE PUBBLICHE (nessuno spoiler)
# ---------------------------------------------------------------------------
RULES = """
!g **Da leggere all'inizio (due minuti).** Il resto si consulta quando serve.
- Giocate in sei, senza master. Una persona è colpevole e lo scopre nella propria parte privata del Prologo.
- Ogni capitolo si apre con una busta, all'arrivo della sua portata. Ha una parte da leggere ad alta voce e una parte privata per ciascuno.
- **Chi è innocente** può mentire solo sul proprio segreto. Su quello che ha visto, sentito o toccato riguardo agli altri può tacere finché nessuno glielo chiede, ma se glielo chiedono direttamente risponde il vero. **Chi è colpevole** può mentire su tutto.
- Le bugie valgono per la storia. Su nascondigli, regole e punteggio nessuno mente, nemmeno chi è colpevole.
- Il posto dove un oggetto è stato nascosto stasera non è un indizio: conta solo quello che dicono i testi.

## Il personaggio
- Ognuno pesca una busta a caso. Dentro ci sono il nome del personaggio, un codice e un badge.
- Il codice si inserisce nell'app (nella versione su carta: si prende il pacchetto con la lettera indicata). Non mostrarlo a nessuno.

## Nascondigli, prima del Prologo
- Il sacchetto con le cose da nascondere sta in salotto. Dentro ci sono **8 pezzi**: 4 oggetti e 4 fogli piegati (D1, D2, D5, D6). I fogli D3 e D4 sono già dentro la scatola di latta.
- Non si sceglie e non è uno a testa: la scheda del personaggio dice a ognuno che cosa prendere (una o due cose), in quale zona nasconderlo e in quale turno.
- Due turni da tre persone, in zone diverse, tre minuti per turno. Si va al sacchetto uno alla volta, si prende solo il proprio e non si commenta. Dopo il turno 1 devono restare 3 pezzi, dopo il turno 2 nessuno.
- Quali oggetti ci sono non è un segreto. Sono segreti **il posto** dove li nascondi e **il contenuto dei fogli**, che restano chiusi.
- Turno 1: chi non nasconde aspetta nell'ingresso, rivolto verso la porta di casa (o fuori sulla porta). Turno 2: chi non nasconde aspetta in cucina con la porta chiusa. Meglio con un po' di musica.
- Un nascondiglio deve essere a vista o quasi, trovabile in due o tre minuti senza spostare mobili. Mai vicino a stufe, camini, candele, forni, prese elettriche o balconi, mai in valigie o borse.

## Capitoli e domande
- Prologo con l'aperitivo, Atto 1 con il primo, Atto 2 con il secondo, Atto 3 con il dolce. Poi voto e Rivelazione.
- Le indicazioni «DEVI dire» e «DEVI chiedere» vanno eseguite entro la fine della portata. Se l'hai già fatto prima, è già fatto.
- Le informazioni si riferiscono a voce. Lo schermo o il foglio privato non si mostrano.

## Perquisizioni
- In ogni atto il testo indica le zone e quante cose ci sono. Si cerca per 7 minuti, tra una portata e l'altra.
- Chi trova qualcosa dice subito «trovato» e l'etichetta (per esempio «D2» o «O1»). Il contenuto lo esamina per primo e può tenerlo per sé fino all'arrivo della portata successiva (nell'Atto 3, fino alle arringhe). Poi lo mette sul tavolo.
- Chi ha nascosto qualcosa può cercare, ma non tocca e non indica il proprio nascondiglio. Se dopo 7 minuti il suo oggetto non è stato annunciato, guida la ricerca con «acqua, fuochino, fuoco».
- Un oggetto con l'etichetta di un atto successivo: si dice «trovato, è dell'Atto N» e si rimette dov'era, chiuso.
- Oggetti con cartellino: il codice si inserisce nell'app, sezione Reperti (nella versione su carta il foglio del reperto è attaccato all'oggetto). Non inserire il codice di un oggetto che hai nascosto tu.

## Prendere un reperto dal tavolo
- Alcune missioni chiedono di far sparire un reperto dal tavolo. Può farlo solo chi ha quella missione, e solo quando il reperto è già sul tavolo.
- Durante le perquisizioni e mentre si compilano le schede di voto i reperti stanno tutti al centro del tavolo, nella ciotola o accanto se sono grandi, e nessuno li tocca.
- Chi vede qualcuno prendere un reperto lo dice subito ad alta voce: il reperto torna sul tavolo e quella missione è fallita. Contestazioni più tarde non valgono.

## Il verbale
- Alla fine di ogni capitolo, prima della portata successiva, si compila il verbale (foglio stampato). Al tre ognuno indica con il dito la persona che sospetta di più, e nella riga del capitolo si scrive l'indicazione di ciascuno.
- Va «a verbale» il nome più indicato (a pari merito, tutti i nomi pari).

## Voto
- Dopo il dolce, un minuto di arringa a testa. Poi ognuno compila la scheda di voto: chi è colpevole (+3), il movente (+2), fino a tre prove o passaggi della dinamica (+1 ciascuno). Sul retro le risposte richieste dalle missioni.
- Anche chi è colpevole compila la scheda, così nessuno se ne accorge, ma ci scrive la persona che ha cercato di far accusare. Dalla scheda non prende punti: guadagna con le proprie missioni.

## Punti
- Si contano la scheda di voto e le quattro missioni di ciascuno (sono nella parte privata del Prologo). Ognuno legge le proprie missioni e dichiara quali ha completato; gli altri controllano con il criterio scritto nella missione.
- Missione «non ammettere il tuo segreto»: fallisce se almeno due persone dichiarano di averti sentito ammetterlo prima che le schede fossero nella ciotola. Dopo il voto si può confessare tutto: non toglie e non dà punti.
- **Spareggio**: a parità vince chi ha indicato la persona colpevole in più capitoli del verbale; se c'è ancora parità, chi ha più prove giuste sulla scheda; poi ex aequo.

## Altro
- Chi ha ucciso ha agito senza complici. Nessuno è entrato da fuori.
- Telefono scarico: usate quello di un'altra persona, premete «Ricomincia», inserite il vostro codice e le parole d'ordine delle buste già aperte.
"""

HOWTO = """
## Scaletta (circa quattro ore e mezza)
- **Arrivo, 15 minuti.** Si leggono le regole essenziali (il riquadro in cima alle Regole).
- **Estrazione, 10 minuti.** Sei buste uguali, mescolate. Ognuno ne pesca una, si apparta e apre la propria scheda.
- **Nascondigli, 10 minuti.** Due turni da tre persone, come scritto nelle schede.
- **Aperitivo, Prologo, 40 minuti.** Busta del Prologo, lettura, parti private, presentazioni, un giro ordinato di domande, verbale.
- **Primo, Atto 1, 50 minuti.** Busta, lettura, parti private. Prima del secondo: perquisizione e verbale.
- **Secondo, Atto 2, 45 minuti.** Come sopra.
- **Dolce, Atto 3, 45 minuti.** Busta, lettura, telefono, perquisizione, verbale.
- **Arringhe e voto, 20 minuti.** Un minuto a testa, poi le schede nella ciotola.
- **Rivelazione e punti, 25 minuti.**

Gli orari li decide la cena. Perquisizioni e verbale stanno bene nei tempi morti, mentre si prepara la portata successiva. Gli orari della storia (18:47, 19:40…) sono quelli della finzione e non coincidono con l'ora vera.
"""

# ---------------------------------------------------------------------------
# SCHEDE BASE (si aprono col codice, prima del Prologo: nessun riferimento al delitto)
# ---------------------------------------------------------------------------
HIDE_RULES = """
!g **Come si nasconde.** Due turni da tre persone, tre minuti per turno. Nel turno 1 chi non nasconde aspetta nell'ingresso rivolto verso la porta di casa; nel turno 2 aspetta in cucina con la porta chiusa. Prendi dal sacchetto solo le cose indicate qui sopra. I fogli piegati non si aprono. Il posto deve essere a vista o quasi, trovabile in due o tre minuti senza spostare mobili. Mai vicino a stufe, camini, candele, forni, prese elettriche o balconi, mai in valigie o borse. Ricordati il punto: se dopo sette minuti di perquisizione nessuno ha detto «trovato», guiderai la ricerca. Quello che nascondi non è una prova del delitto contro di te.
"""

BASE = {}

BASE["alex"] = """
## Chi sei (da leggere ad alta voce alle presentazioni)
> «Sono Alex Ruggeri. Dopo economia ho fondato Baitly, un'app per prenotare i rifugi. Ha un assistente con intelligenza artificiale, BaitBot, che risponde ai clienti a qualsiasi ora. Il 7 gennaio ho un incontro con un fondo di investimento di Milano. Il Capodanno del 2016 l'ho passato qui, con quella che chiamavamo la Banda della Baita.»

## Cosa indossare
Il badge con il nome. Se vuoi, un cordino porta badge al collo. Tieni il telefono in mano e ogni tanto controllalo.

## Da nascondere (turno 1)
I fogli piegati **D1** e **D2**, entrambi **in cucina**, in due punti diversi: in un pensile, in dispensa dietro un pacco di pasta, in un cassetto che stasera non serve. Se mangiate in cucina, scegli i punti più lontani dal tavolo. Niente forno, frigorifero o piano cottura.
""" + HIDE_RULES

BASE["dani"] = """
## Chi sei (da leggere ad alta voce alle presentazioni)
> «Sono Dani Ferrante. Faccio la specializzazione in anestesia a Padova. Nel tempo libero curo @dani.verde, una pagina di ricette vegetali con quarantamila follower e un paio di sponsor. Il mio motto è "il corpo è un tempio". Nel 2016 ero qui anch'io.»

## Cosa indossare
Il badge con il nome. Se vuoi, una penna nel taschino.

## Da nascondere (turno 2)
L'oggetto **O1** (ciabatta elettrica con cartellino) **nell'ingresso**: dentro uno stivale della scarpiera, dietro le giacche appese lontano dal quadro elettrico, in un cesto. Se la casa non ha un vero ingresso, vicino alla porta di casa.
""" + HIDE_RULES

BASE["gabri"] = """
## Chi sei (da leggere ad alta voce alle presentazioni)
> «Sono Gabri Lanza. Faccio video per Instagram e TikTok: case di montagna, coperte, candele alla vaniglia, e la ring light sempre accesa. Da un anno canto. "Neve a dicembre" è mia: trenta milioni di ascolti e Sanremo Giovani. Nel 2016 ero qui, ed è stato il miglior Capodanno della mia vita.»

## Cosa indossare
Il badge con il nome. Se vuoi, occhiali da sole in testa anche in casa.

## Da nascondere (turno 1)
Gli oggetti **O2** (scatola di latta con cartellino; dentro devono esserci i fogli piegati D3 e D4, se mancano mettili tu senza aprirli) e **O4** (vaschetta vuota con cartellino), entrambi **in salotto**, in due punti diversi: sotto il divano, dietro un cuscino, dietro una tenda, in fondo alla libreria. Lontano dalla stufa o dal camino.
""" + HIDE_RULES

BASE["sasha"] = """
## Chi sei (da leggere ad alta voce alle presentazioni)
> «Sono Sasha Moretti. Ho lavorato un anno in una società di consulenza a Milano, poi ho avuto un burnout e ho cambiato vita. Dal 2022 ho uno studio di yoga e meditazione, si chiama Respira. Oggi pomeriggio ho acceso un po' di palo santo in salotto, spero non vi abbia dato fastidio. Nel 2016 ero qui anch'io.»

## Cosa indossare
Il badge con il nome. Se vuoi, un braccialetto di perline o una sciarpa morbida. Parla piano.

## Da nascondere (turno 2)
L'oggetto **O3** (mazzo di chiavi con cartellino) **in zona notte**: nella tasca di una giacca appesa che nessuno userà stasera, in un cassetto vuoto del bagno, dentro una scarpa in una camera. Se la casa è su un piano solo, in bagno.
""" + HIDE_RULES

BASE["vale"] = """
## Chi sei (da leggere ad alta voce alle presentazioni)
> «Sono Vale Bonetti. Ho una pasticceria in Città Alta a Bergamo, Dolce Vale. La nostra Torta della Nonna ha vinto il premio come miglior torta della Lombardia 2025, e il sabato mattina c'è la coda fuori dalle sette. La ricetta non la do a nessuno. Nel 2016 ero qui, e il dolce lo portavo già io.»

## Cosa indossare
Il badge con il nome. Se vuoi, un canovaccio sulla spalla.

## Da nascondere (turno 1)
Il foglio piegato **D5 in zona notte** (camere, bagno di sopra, corridoio): sotto un cuscino, sopra un comodino sotto un libro, in un cassetto vuoto. Se la casa è su un piano solo, nel corridoio o in bagno.
""" + HIDE_RULES

BASE["fede"] = """
## Chi sei (da leggere ad alta voce alle presentazioni)
> «Sono Fede Carraro. Della Banda sono l'unica persona rimasta a vivere in valle: insegno sci ai bambini e faccio volontariato nel Soccorso Alpino. Questa baita la conosco dal Capodanno del 2016.»

## Cosa indossare
Il badge con il nome. Se vuoi, un berretto di lana o una torcia frontale al collo.

## Da nascondere (turno 2)
Il foglio piegato **D6 in salotto**, dalla parte opposta rispetto alla stufa o al camino: dietro una cornice, sotto un libro, sotto un sottobicchiere su una mensola. Almeno due metri da qualsiasi fonte di calore.
""" + HIDE_RULES

# ---------------------------------------------------------------------------
# PIANTA della baita della storia (valida per tutti, anche se la casa vera è diversa)
# ---------------------------------------------------------------------------
MAPPA = """
<div class="mappa"><svg viewBox="0 0 340 250" role="img" aria-label="Pianta della baita della storia">
<g fill="none" stroke="currentColor" stroke-width="2">
<rect x="10" y="10" width="150" height="100"/><rect x="160" y="10" width="170" height="100"/>
<rect x="80" y="110" width="180" height="70"/><rect x="10" y="110" width="70" height="70"/>
<rect x="140" y="200" width="110" height="34" stroke-dasharray="5 4"/>
</g>
<g stroke="#ff9a3c" stroke-width="5">
<line x1="160" y1="45" x2="160" y2="75"/><line x1="100" y1="110" x2="130" y2="110"/><line x1="215" y1="110" x2="245" y2="110"/>
<line x1="80" y1="130" x2="80" y2="155"/><line x1="180" y1="180" x2="210" y2="180"/><line x1="260" y1="130" x2="260" y2="160"/>
</g>
<line x1="195" y1="182" x2="195" y2="198" stroke="currentColor" stroke-width="1.5" stroke-dasharray="3 3"/>
<g fill="currentColor" font-family="sans-serif" font-size="11" text-anchor="middle">
<text x="85" y="55" font-weight="700">CUCINA</text><text x="245" y="45" font-weight="700">SALOTTO</text>
<text x="170" y="132" font-weight="700">INGRESSO</text><text x="45" y="148" font-weight="700" font-size="10">BAGNO</text>
<text x="170" y="148" font-size="8.5">quadro elettrico</text><text x="170" y="158" font-size="8.5">dietro le giacche</text>
<text x="300" y="90" font-size="9">stufa</text><text x="245" y="68" font-size="8.5">scala per il</text><text x="245" y="79" font-size="8.5">piano di sopra</text>
<text x="195" y="215" font-size="9" font-weight="700">CANTINA</text><text x="195" y="227" font-size="8">(scale in giù)</text>
<text x="295" y="141" font-size="8.5">porta</text><text x="295" y="151" font-size="8.5">di casa</text>
<text x="170" y="246" font-size="8">piano di sopra: corridoio, camere, secondo bagno</text>
</g></svg></div>
"""

PERCORSI = """
!g **La baita della storia.** Valgono questi percorsi, anche se la vostra casa è fatta diversamente.
- Nell'ingresso ci sono la porta di casa, la porta della cantina, la porta del bagno del piano terra e il quadro elettrico, dietro le giacche appese.
- Dall'ingresso si va in cucina e in salotto. Cucina e salotto comunicano anche direttamente, con una porta sempre aperta.
- La scala per il piano di sopra parte dal salotto. Sopra ci sono il corridoio, le camere e un secondo bagno.
- Per andare dalla cantina al salotto si passa per forza dall'ingresso.
"""

# ---------------------------------------------------------------------------
# PROLOGO
# ---------------------------------------------------------------------------
FATTI_0 = """
!g **Fatti accertati**
- 17:30. Ludo annuncia che a mezzanotte aprirà la capsula in diretta.
- 18:30 circa. Smette di nevicare.
- 18:44. Ultimo messaggio di Ludo: scende in cantina.
- Dalle 18:47 alle 19:03. Blackout in tutta la casa. Alle 19:03 Fede riattacca la corrente dal quadro elettrico nell'ingresso.
- 19:40. Dani trova Ludo morto in fondo alle scale della cantina.
- Dopo le 18:30 nessuno è entrato o uscito dalla casa.
"""

PROLOGO_SHARED = """
Sono le otto passate del 30 dicembre 2026. Alle cinque una valanga ha chiuso la strada al tornante del Crocifisso. Fino a domattina non sale e non scende nessuno.

Il 30 dicembre 2016 eravate in sette, tutti con diciassette anni, a passare il Capodanno qui, nella baita della nonna di Ludo: la Banda della Baita. Quella sera Ludo propose una capsula del tempo, una scatola di latta dei biscotti in cui ognuno mise una lettera con una cosa mai detta a nessuno. Propose anche il Fondo della Banda: cento euro a testa in Bitcoin, da dividere dopo dieci anni. Le dodici parole che servono per accedere al portafoglio finirono in una busta dentro la scatola. Chi creò il portafoglio e chi scrisse le parole, ognuno lo ricorda a modo suo. La scatola venne murata in fondo alla cantina, dietro i barattoli di marmellata di nonna Pina: NON APRIRE FINO AL 30/12/2026.

Ludovico Zanardi, Ludo, oggi conduce Scheletri, il podcast più ascoltato del paese: gente comune che gli confessa i propri segreti, e lui che li racconta. A novembre vi ha scritto uno per uno: stessa baita, stessa data, si apre la capsula.

Siete arrivati nel pomeriggio. Alle 17:30 Ludo vi ha chiamato in salotto, dove Sasha aveva acceso il palo santo, ha distribuito la cioccolata calda e ha detto:

> «Stanotte a mezzanotte apriamo la capsula, in diretta. Puntata speciale di Scheletri, trecentomila persone in ascolto. Tranquilli, le lettere non le ho lette. Quasi tutte.»

Ha riso solo lui. Poi ognuno è andato per conto suo. Verso le 18:30 ha smesso di nevicare. Alle 18:44 Ludo ha scritto sul gruppo:

<div class="phone">Ludo, 18:44<br>Scendo in cantina a prendere una cosa. A mezzanotte qualcuno di voi smette di dormire tranquillo 😈</div>

Alle 18:47 è saltata la corrente in tutta la casa, Wi-Fi compreso. Restavano la luce della stufa in salotto e le torce dei telefoni. Alle 19:03 la luce è tornata e dall'ingresso Fede ha gridato «Fatto!».

Alle 19:40 Dani ha urlato dalla cantina. Ludo era in fondo alle scale, a faccia in giù, con la testa in una pozza di sangue. Accanto c'era il vecchio ferro da stiro in ghisa di nonna Pina, quello che si usa come fermaporta. Era morto.

Alle 19:50 avete chiamato il 112. Strada chiusa: i carabinieri salgono all'alba con il gatto delle nevi. Non toccate niente e non uscite. Alle 20:00 il vento ha fatto saltare l'antenna e da allora non c'è linea. Fede ha fatto il giro della casa con la torcia frontale: la neve caduta fino alle 18:30 è intatta. Chi ha ucciso Ludo è una delle sei persone a questo tavolo. All'alba i carabinieri vorranno un verbale.
""" + MAPPA + PERCORSI + """
!w **Adesso**
1. Appendete il cartello SCENA DEL CRIMINE alla porta della cantina. Se la casa non ha una cantina, scegliete una porta chiusa: da ora è quella.
2. Ognuno legge in silenzio la propria parte privata del Prologo.
3. A turno ognuno legge ad alta voce il proprio «Chi sei» e dice dov'era quando è saltata la luce.
4. Un giro di domande in senso orario: **una domanda a testa**, a una persona a scelta. Poi domande libere.
5. Prima del primo: verbale.

Ricordate: chi è innocente può tacere, ma se gli chiedono direttamente cosa ha visto o sentito deve rispondere il vero.
""" + FATTI_0

PRIV = {}
PRIV["prologo"] = {}

def missioni_segreto(cosa):
    return ("1. **Il segreto (+2).** Arriva al voto senza ammettere ad alta voce " + cosa + ". "
            "*Verifica: fallisce se almeno due persone dichiarano di avertelo sentito ammettere prima che le schede fossero nella ciotola.*")

def missioni_duello(nome):
    return ("2. **Il segreto di " + nome + " (+1, +2).** Scopri il segreto di " + nome + ": +1 se lo scrivi giusto sul retro della scheda di voto; "
            "altri +2 se " + nome + " lo ammette ad alta voce davanti ad almeno due persone prima che le schede siano nella ciotola. "
            "Puoi convincere, barattare, promettere. " + nome + " ha la missione opposta. "
            "*Verifica: la Rivelazione per lo scritto, due testimoni per l'ammissione.*")

MISSIONE_VERBALE = ("4. **Il primo sospetto (+1).** Nel verbale dell'Atto 1 hai indicato la persona colpevole. "
                    "*Verifica: la tua casella nella riga dell'Atto 1 e la Rivelazione.*")

PRIV["prologo"]["alex"] = """
!! **Sei innocente.** Non hai ucciso Ludo, ma hai diverse cose da nascondere.

## Tu e Ludo
Amicizia lunga, poi negli ultimi anni rivalità. Ludo chiamava Baitly «l'app che prenota rifugi che non rispondono al telefono». A novembre ti ha detto: «Prima o poi faccio una puntata sulle startup finte. Indovina chi invito.»

## Il tuo segreto
Baitly non ha nessuna intelligenza artificiale. **BaitBot sei tu.** Di notte rispondi ai clienti dal telefono scrivendo «Sono BaitBot, come posso aiutarti?». Quando dormi ti sostituisce tuo cugino Ivano, che scrive tutto in maiuscolo. Il 7 gennaio gli investitori vogliono vedere l'IA dal vivo.

## Il Fondo della Banda
Baitly ha soldi per due mesi. Il Fondo potrebbe valere decine di migliaia di euro. Alle 16:00 hai chiesto a Ludo se stanotte lo avreste diviso. Ludo ha riso: «Il Fondo? Vedrai a mezzanotte. Ci sarà da ridere, per quasi tutti.» Alle 18:31 gli hai scritto: «Dobbiamo parlare del fondo. ADESSO.» Nessuna risposta.

Alle 18:35, in salotto, hai detto a Sasha una frase che adesso suona male: «Se il Fondo vale quello che penso, stasera me lo prendo, con o senza Ludo.»

## Il blackout
- 18:40. Con Vale decidete di perquisire la camera di Ludo per trovare la capsula prima di mezzanotte. Tu vuoi le dodici parole del Fondo. Vale dice di dover recuperare «una cosa» e non spiega cosa. Aspettate nel corridoio del piano di sopra.
- 18:43. Ludo esce dalla camera e scende le scale con il telefono in mano.
- 18:45. Entrate nella camera di Ludo. Sul letto c'è lo zaino del podcast, con il microfono.
- 18:47. Salta la luce. Continuate con le torce dei telefoni, senza parlare.
- La capsula non c'è. Sulla scrivania c'è una cartellina con dentro **una lettera del 2016 di Gabri** e un foglio scritto da Ludo, «SCALETTA DIRETTA – MEZZANOTTE». Fai una foto al foglio, ma è mossa. Si leggono solo le prime righe:
<div class="phone">1) ALEX: chi c'è davvero dietro il bot?<br>2) VALE: lo scontrino!!<br>3) DANI: porchetta-gate<br>(il resto è illeggibile)</div>
- La lettera di Gabri la leggete in fretta. In sostanza dice che «Neve a dicembre» l'ha scritta Ludo nel 2016 e che Gabri l'ha copiata.
- Rimettete tutto a posto. 19:03, torna la luce. 19:04, uscite: prima Vale, che scende in salotto, poi tu, verso la tua camera.

Per tutto il blackout eri con Vale al piano di sopra. È un alibi, ma per usarlo devi ammettere di aver frugato nella camera di Ludo.

## Cosa sai
- La canzone di Gabri non è di Gabri.
- Vale e Dani hanno qualcosa da nascondere (righe 2 e 3 della scaletta). La riga 1 riguarda te.
- Nel 2016 il portafoglio Bitcoin secondo te lo creò Gabri, che già allora sapeva usare qualsiasi app. Non ne hai la certezza.

## Cosa puoi dire
Puoi mentire solo per proteggere il tuo segreto e su cosa stavi facendo. Per ora puoi dire che eri al piano di sopra. Non puoi inventare fatti sugli altri.

## Missioni
""" + missioni_segreto("che BaitBot sei tu") + "\n" + missioni_duello("Fede") + """
3. **Gli investitori (+1).** Nella tua busta c'è una lettera d'intenti di Baitly da ritagliare. Falla firmare da almeno due persone diverse prima del voto. *Verifica: mostri il foglio con le due firme.*
""" + MISSIONE_VERBALE + """

!w **DEVI chiedere** durante l'aperitivo a Sasha: «Ti ricordi chi creò il portafoglio del Fondo, nel 2016?»
"""

PRIV["prologo"]["vale"] = """
!! **Sei innocente.** Non hai ucciso Ludo. Ma se a mezzanotte la diretta fosse partita, per la tua pasticceria sarebbe finita.

## Tu e Ludo
Ludo mangia i tuoi dolci dal liceo. A inizio dicembre è passato in pasticceria, ha assaggiato la Torta della Nonna e ha detto: «Buona. Sa di supermercato. Anzi, di discount.»

## Il tuo segreto
La Torta della Nonna premiata come miglior torta della Lombardia **è la torta surgelata del discount MegaSconto, 4,99 euro.** La scongeli, la scaldi, ci metti lo zucchero a velo e la vendi a 32 euro. Il resto della pasticceria lo fai davvero tu. Ludo ha trovato uno scontrino, non sai come, e voleva parlarne in diretta.

## La tua lettera del 2016
Nella capsula c'è la tua lettera. Ricordi cosa avevi confessato: in gita a Barcellona il portafoglio del professor Vianello l'avevi trovato tu, ci avevi comprato quattordici churros e poi l'avevi rimesso nella sua giacca.

## Il pomeriggio
- 16:30. Mentre portavi in casa la spesa, dietro la legnaia hai sentito Ludo e Fede litigare. Hai capito solo una frase di Ludo, detta a voce alta: **«O paghi, o lo dico a mia madre. E a mezzanotte lo dico in diretta.»** Non sai di cosa parlassero.
- Dalle 17:30 alle 18:30 hai passato l'ora in salotto, con la cioccolata e il fumo del palo santo di Sasha: hai ancora quell'odore sul maglione.

## Il blackout
- 18:40. Con Alex decidete di perquisire la camera di Ludo prima di mezzanotte. Alex cerca la capsula e le dodici parole del Fondo. Tu cerchi lo scontrino, o qualunque cosa Ludo abbia su di te.
- 18:43. Ludo esce dalla camera e scende con il telefono in mano. 18:45, entrate. Sul letto c'è lo zaino del podcast.
- 18:47. Salta la luce. Continuate con le torce dei telefoni.
- Niente capsula, niente scontrino. Sulla scrivania c'è una cartellina: dentro **una lettera del 2016 di Gabri** e un foglio di Ludo, «SCALETTA DIRETTA – MEZZANOTTE». Alex lo fotografa, ma la foto viene mossa. Tu fai in tempo a leggere le prime righe: «1) ALEX… 2) VALE: lo scontrino!! 3) DANI: porchetta-gate». Poi ti cade la torcia.
- La lettera di Gabri dice, in sostanza, che «Neve a dicembre» l'ha scritta Ludo nel 2016 e che Gabri l'ha copiata.
- 19:03, torna la luce. 19:04, lasci la camera prima di Alex e scendi la scala che porta in salotto.
- **19:05. In salotto Sasha è sul tappeto davanti alla stufa**, gambe incrociate, occhi chiusi. Chiedi «Tutto bene?». Risposta: «Namasté», senza aprire gli occhi.

Per tutto il blackout eri con Alex al piano di sopra. Per dirlo devi ammettere la perquisizione.

## Cosa sai
- La canzone di Gabri non è di Gabri.
- Fede e Ludo hanno litigato alle 16:30.
- Del 2016 ricordi una penna verde che girava sul tavolo e una busta verde per le dodici parole. Non ricordi chi scriveva.

## Cosa puoi dire
Puoi mentire solo per proteggere il tuo segreto e su cosa stavi facendo. Non puoi inventare fatti sugli altri.

## Missioni
""" + missioni_segreto("la verità sulla Torta della Nonna") + "\n" + missioni_duello("Dani") + """
3. **Lo scontrino (+1).** Se salta fuori uno scontrino che ti riguarda, quando è sul tavolo fallo sparire senza farti vedere (regola «Prendere un reperto dal tavolo»). *Verifica: alla Rivelazione lo scontrino è in tuo possesso e nessuno ti ha fermato.*
""" + MISSIONE_VERBALE + """

!w **DEVI dire** durante l'aperitivo, quando si parla del blackout: «Alle 19:05 ho visto Sasha in salotto che meditava.» È vero. Non hai l'obbligo di dire da dove arrivavi.
"""

PRIV["prologo"]["gabri"] = """
!! **Sei innocente.** Non hai ucciso Ludo, ma hai due segreti e uno dei due vale trenta milioni di ascolti.

## Tu e Ludo
Il 30 dicembre 2016, davanti alla stufa, Ludo suonò alla chitarra una canzone sua, «Neve a dicembre». Tu la ricopiasti sul diario parola per parola. Nel 2025 l'hai incisa cambiando due accordi: trenta milioni di ascolti, Sanremo Giovani, un contratto con una casa discografica. Ludo non ha mai detto niente, fino a oggi.

Alle 17:40 Ludo ti ha preso il braccio e ha detto piano: «A mezzanotte leggo la tua lettera del 2016, quella sulla canzone. Senza rancore.» Alle 17:58 gli hai scritto: «ti prego, non stasera. ne parliamo?» Nessuna risposta.

## Il segreto principale
La canzone non è tua.

## Il segreto minore
**Il blackout l'hai causato tu.** Alle 18:47, in camera, per girare un video, hai attaccato alla stessa ciabatta phon, piastra, stufetta elettrica e l'alimentatore della ring light. È saltato tutto e si è sentito odore di plastica bruciata.

## Il 2016
Allora ti chiedevano aiuto per qualsiasi app, ma il portafoglio del Fondo non l'hai creato tu: non sapevi nemmeno cosa fosse un Bitcoin. Ricordi Ludo che dettava, ridendo. Chi scriveva non lo ricordi.

## Il blackout
- 18:47. Buio in camera tua.
- 18:50. Stacchi la ring light, che ha una piccola batteria, dal suo cavo e la usi come lampada fioca per scendere la scala, che arriva in salotto. Cerchi qualcuno che sappia dov'è il quadro elettrico.
- 18:52 circa. Attraversi il salotto verso la cucina con la ring light puntata sul pavimento per non inciampare: non guardi il tappeto. Dall'ingresso senti qualcuno che impreca contro il quadro elettrico: è la voce di Fede.
- 18:53. In cucina, al buio, urti qualcuno che sta masticando, sa di affumicato e dice «scusa» con la bocca piena. Dalla voce è Dani.
- 18:54. Torni in camera passando di nuovo dal salotto, di corsa. Al buio ci metti qualche minuto a trovare la ciabatta dietro il letto: verso le 19:01 stacchi la sua spina dal muro, lasciando tutto attaccato. Alle 19:03 torna la luce.
- 19:10. Porti la ciabatta, con tutto attaccato, nell'ingresso e la nascondi. Nella casa vera stasera l'ha nascosta un'altra persona, ma nella storia è opera tua.

## Cosa puoi dire
Puoi mentire su cosa facevi in camera, sul blackout e sulla canzone. Non puoi mentire su ciò che hai visto o sentito degli altri: se ti chiedono direttamente se hai visto o sentito qualcuno durante il blackout, rispondi il vero (Fede all'ingresso alle 18:52, Dani in cucina alle 18:53; il salotto non l'hai guardato).

## Missioni
""" + missioni_segreto("che la canzone non è tua") + "\n" + missioni_duello("Alex") + """
3. **La lettera (+1).** Qualcuno, oltre a Ludo, ha letto la tua lettera del 2016 stasera, prima che venisse trovata. Fai in modo che lo ammetta ad alta voce davanti a tutti. *Verifica: al conteggio quella persona conferma di averlo detto.*
""" + MISSIONE_VERBALE + """

!w **DEVI chiedere** durante l'aperitivo a Sasha: «E tu cosa facevi quando è saltata la luce?»
"""

PRIV["prologo"]["dani"] = """
!! **Sei innocente.** Non hai ucciso Ludo. Però il corpo l'hai trovato tu, e di solito si sospetta prima di chi trova il corpo.

## Tu e Ludo
Al liceo Ludo ti portava a tutte le sagre. Ad agosto ti ha mandato una foto: tu alla sagra della porchetta di Ariccia, con un panino grande come un avambraccio. Sotto aveva scritto «il corpo è un tempio». Da allora ogni tanto ti scrive «porchetta-gate». Se quella foto esce, il contratto con VegaVita, lo sponsor che ti paga 2.000 euro al mese, salta.

## Il tuo segreto
**Non sei vegan.** Ci hai provato per tre settimane nel 2021. Da allora fingi. In valigia hai portato mezzo chilo di speck e l'hai messo in frigo avvolto nella stagnola, con scritto sopra «TOFU AFFUMICATO».

Il latte d'avena ti fa schifo, ma tutti pensano che sia la tua bevanda preferita.

## Il blackout
- 18:45. In cucina non c'è nessuno e apri il pacchetto del «tofu affumicato».
- 18:47. Salta la luce. Continui a mangiare al buio.
- Dalle 18:50 fino al ritorno della luce senti **Fede all'ingresso che impreca contro il quadro elettrico**, quasi senza pause. C'è solo un minuto di silenzio, verso le 18:51. Un paio di volte la luce torna per un secondo e salta di nuovo.
- 18:53 circa. Qualcuno arriva dal salotto con una luce fioca ad anello puntata sul pavimento e ti urta. Il cerchio è rigido, forse una ring light; la persona dice «scusa». Rispondi «scusa» con la bocca piena e non capisci chi sia. Profuma di vaniglia.
- 19:00 circa. Ti sciacqui la bocca al lavello (alito da speck), sempre al buio. Fino alle 19:03, quando torna la luce, non esci mai dalla cucina.
- 19:40. Con la vaschetta vuota dello speck in tasca apri la porta della cantina, che era chiusa, e scendi per buttarla nei bidoni della plastica dove nessuno guarda. In fondo alle scale c'è Ludo. Urli e corri su a chiamare gli altri. Mentre scendono, infili la vaschetta sotto un cuscino del salotto, poi torni giù.
- Controlli Ludo: è morto. Il referto lo racconterai nell'Atto 1.

## Cosa puoi dire
Puoi mentire su cosa facevi in cucina (per esempio «stavo bevendo un bicchiere d'acqua») e sul motivo per cui alle 19:40 eri in cantina («le patate»). Non puoi mentire su ciò che hai visto o sentito degli altri.

## Missioni
""" + missioni_segreto("lo speck") + "\n" + missioni_duello("Gabri").replace("Scopri il segreto di Gabri", "Scopri il segreto di Gabri che riguarda la canzone") + """
3. **Il biglietto (+1).** Se in cucina salta fuori un biglietto sul latte d'avena, tutti penseranno che sia tuo. Non lo è. Scrivi sul retro della scheda di voto chi l'ha scritto. *Verifica: confronto con la Rivelazione.*
""" + MISSIONE_VERBALE + """

!w **DEVI chiedere** durante l'aperitivo ad Alex: «E tu dov'eri durante il blackout?»
"""

PRIV["prologo"]["fede"] = """
!! **Sei innocente.** Non hai ucciso Ludo, ma oggi pomeriggio gli hai detto una frase che ora suona molto male.

## Tu e Ludo
Nel 2016 Ludo ti diede una copia delle chiavi della baita, «per le emergenze, visto che sei l'unica persona del gruppo che vive quassù». Se n'è dimenticato per dieci anni. Tu no.

## Il tuo segreto
**Da tre inverni, da gennaio a marzo, dormi in questa baita di nascosto.** In valle un monolocale costa 1.400 euro al mese, sono quasi tutti affitti brevi, e con lo stipendio da insegnante di sci non ci arrivi. La famiglia di Ludo d'inverno non sale mai. Hai anche la chiave della cassetta della posta. Ieri Ludo ha trovato il tuo sacco a pelo e i tuoi scarponi nell'armadio della cantina.

## Le 16:30
Dietro la legnaia Ludo ti ha detto: «Tre inverni gratis. O mi dai seimila euro, o lo dico a mia madre. E a mezzanotte lo dico in diretta.» Hai risposto a denti stretti: **«Prova a farlo e vedi.»**

## Il blackout
- 18:47. Sei nel bagno del piano terra, che dà sull'ingresso. Buio.
- 18:50. Esci nell'ingresso. Sai dov'è il quadro elettrico, dietro le giacche appese: negli inverni passati ci hai messo le mani molte volte. Ogni volta che rialzi l'interruttore scatta di nuovo, quindi qualcosa in casa è ancora attaccato. Imprechi, a voce alta.
- 18:51 circa. Per un minuto stai in piedi sulla panca della scarpiera, in silenzio, a tastare dietro le giacche per capire se c'è un secondo interruttore. Non c'è.
- 18:55. Il telefono arriva al 2% e la torcia si spegne. Buio completo. Continui a tentoni.
- 19:03. L'interruttore finalmente tiene. «Fatto!»
- Dalle 19:05 alle 19:40 sei in cucina ad aiutare con la cena. Alle 19:50 prendi la torcia frontale dallo zaino per fare il giro della casa.

## Cosa puoi dire
Puoi mentire su quanto conosci la casa e sui tuoi inverni quassù. Non puoi mentire su quello che hai sentito e fatto all'ingresso.

## Missioni
""" + missioni_segreto("che d'inverno vivi qui") + "\n" + missioni_duello("Vale") + """
3. **Le chiavi (+1).** Se salta fuori un mazzo di chiavi con il portachiavi del Soccorso Alpino, alla Rivelazione deve essere nella tua tasca. Se è sul tavolo, puoi prenderlo solo senza farti vedere (regola «Prendere un reperto dal tavolo»). *Verifica: lo tiri fuori dalla tasca e nessuno ti ha fermato.*
""" + MISSIONE_VERBALE + """

!w **DEVI chiedere** durante l'aperitivo a Vale: «E tu dov'eri durante il blackout?»
"""

PRIV["prologo"]["sasha"] = """
<div class="box warn" style="font-size:1.25em;text-align:center"><b>Hai ucciso tu Ludo.</b></div>

Nessuno lo sa. Hai tutta la cena per farla franca.

## Il Fondo
Nel 2016 eri la persona più nerd della Banda. **Il portafoglio Bitcoin del Fondo l'hai creato tu**, e le dodici parole le hai scritte tu su un cartoncino, con la tua penna verde (scrivi solo in verde da sempre) e dei piccoli soli disegnati accanto ai numeri. Prima di chiudere la busta, senza farti vedere, hai fotografato le parole. Nella lettera per la capsula l'hai confessato. Avevi diciassette anni.

Il 14 novembre 2021 avevi un burnout e molti debiti. **Hai svuotato il portafoglio**: 0,82 Bitcoin, circa 45.000 euro in quel momento. Hai pagato i debiti e hai aperto lo studio Respira. A chi chiede, dici che è stato un prestito di famiglia.

## Cosa aveva scoperto Ludo
A dicembre Ludo ha controllato il portafoglio: nel 2016 si era salvato l'indirizzo pubblico, lo stesso scritto fuori dalla busta verde. Saldo zero dal 14 novembre 2021. Si è ricordato della penna verde e dei soli. Stamattina ha aperto la capsula, ha letto la tua lettera e alle 18:15 ti ha detto all'orecchio: «Alle 18:45 in cantina. Restituisci tutto, al valore di oggi, moltiplicato per sette. Altrimenti a mezzanotte lo sanno trecentomila persone.»

## Cosa è successo davvero (non dirlo mai)
- 17:50. In cucina attacchi al frigo un biglietto: «Il latte d'avena è MIO». Penna verde, un sole al posto della firma.
- 18:46. Dal salotto passi nell'ingresso (la porta del bagno del piano terra è chiusa: dentro c'è Fede) e scendi in cantina. Ludo ha la capsula aperta su uno scaffale e la tua lettera in mano. Ride: «Anche Gabri passerà una brutta mezzanotte. La sua lettera ce l'ho già in camera.»
- 18:47. Blackout. Ludo: «Perfetto, sembra già una puntata.» Discutete a bassa voce, in fondo alla cantina, con la torcia del suo telefono.
- 18:51 circa. Ludo ti volta le spalle per risalire. In cima alle scale c'è il ferro da stiro di nonna Pina, il fermaporta. Lo colpisci due volte. Ludo cade giù per le scale. La porta della cantina, senza fermaporta, si richiude.
- Dalle 18:52 alle 18:57. Con la torcia del telefono sistemi la scena come una caduta. Gli togli di mano la tua lettera e prendi la capsula. Le altre lettere e la busta verde restano dentro.
- 18:58. Riapri la porta della cantina, che cigola, e attraversi l'ingresso. Al buio, vicino al quadro elettrico, la voce di Fede dice: «Ludo? Sei tu? Fammi luce.» Non rispondi e vai in salotto. La scatola di latta sbatacchia.
- 18:59. In salotto butti la lettera nella stufa e nascondi la capsula. Stasera, nella casa vera, l'ha nascosta un'altra persona: non sai dove.
- 19:00. Ti siedi sul tappeto davanti alla stufa, gambe incrociate, occhi chiusi. Le cuffiette sono ancora sul cuscino da meditazione, dove le avevi lasciate prima di scendere.
- 19:03. Torna la luce. 19:05, scende Vale: «Tutto bene?» Rispondi «Namasté».

## La tua versione
> «Dalle 18:40 alle 19:10 ero in salotto a meditare davanti alla stufa, con le cuffiette e una meditazione guidata. Occhi chiusi. Non ho visto né sentito niente.»

Vale ti ha visto alle 19:05: usalo. Se la versione cede, la seconda linea è pronta prima che serva: **verso le 18:50 hai fatto la scala per andare al bagno di sopra, al buio, per qualche minuto**. Al piano di sopra nessuno ti ha visto (chi era lassù stava in una camera con la porta chiusa).

## Cosa puoi fare
Puoi mentire su tutto, tranne su nascondigli, regole e punti. I suggerimenti del dossier sono consigli.

## Cosa potrebbero sapere gli altri
- Fede era all'ingresso dalle 18:50 alle 19:03. Potrebbe aver sentito qualcosa.
- Qualcuno potrebbe essere passato dal salotto durante il blackout.
- Il biglietto del latte d'avena, se salta fuori, potrebbe essere attribuito a Dani, che si dichiara vegan. Non correggere nessuno.
- L'odore di palo santo ce l'ha chi è stato in salotto nel pomeriggio: tu, e anche Vale, che ci ha passato un'ora con la cioccolata.

## Su chi spostare i sospetti
- **Gabri**, se si scopre chi ha fatto saltare la luce: un blackout proprio mentre Ludo era in cantina.
- **Fede**: era all'ingresso, a due passi dalla porta della cantina, al buio e senza testimoni. Alle 16:30 hai visto dalla finestra Ludo e Fede discutere dietro la legnaia.
- **Alex**: alle 18:35 ti ha detto «Se il Fondo vale quello che penso, stasera me lo prendo, con o senza Ludo». È vero, puoi ripeterlo.

## Se ti chiedono del 2016
Chi creò il portafoglio? «Mi sembra Ludo. O forse Alex, era roba da startup.»

## Missioni
1. **Farla franca (+3).** Non essere la persona più votata. Se sei a pari merito al primo posto: +1. *Verifica: lo spoglio.*
2. **Voti sbagliati (+1 per voto).** Sulla tua scheda non scrivi il tuo nome: scrivi la persona che cerchi di far accusare. Un punto per ogni altra persona che vota qualcuno che non sei tu, e un punto in più per ogni voto che va proprio alla persona che hai scritto. Dalla scheda non prendi altri punti. *Verifica: lo spoglio.*
3. **Fumo negli occhi (+1 per capitolo).** Un punto per ogni capitolo del verbale, dal Prologo all'Atto 3, in cui almeno due persone indicano qualcuno che non sei tu. *Verifica: il verbale.*
4. **Il frammento (+2).** Se salta fuori un foglio bruciato (dalla stufa), quando è sul tavolo fallo sparire senza farti vedere. *Verifica: alla Rivelazione il foglio è in tuo possesso e nessuno ti ha fermato.*

!w **DEVI**, durante l'aperitivo, raccontare con calma la tua versione del blackout.
"""


# ---------------------------------------------------------------------------
# ATTO 1
# ---------------------------------------------------------------------------
ATTO1_SHARED = """
Mentre servite il primo, Dani riferisce quello che ha visto chinandosi su Ludo alle 19:41.

## Il referto di Dani
- Due colpi alla nuca, dati da dietro con un oggetto pesante e appuntito. La ferita è triangolare, compatibile con la punta del ferro da stiro, sporca di sangue.
- Le ferite della caduta sono superficiali. Ludo è caduto dalle scale dopo essere stato colpito: qualcuno ha cercato di far passare la cosa per un incidente.
- Ludo dava le spalle a chi l'ha colpito. Non ci sono segni di lotta.
- Lo smartwatch di Ludo ha registrato l'ultimo battito alle 18:53. Il cuore si è fermato pochi minuti dopo i colpi: Ludo è stato colpito tra le 18:48 e le 18:53, durante il blackout.

## La cantina
- Il ferro da stiro di solito sta in cima alle scale, contro la porta, che altrimenti si chiude da sola. Chi ha colpito l'ha preso lì.
- In fondo, la nicchia dietro i barattoli è vuota. Sullo scaffale accanto c'è un rettangolo senza polvere, grande come una scatola di biscotti. La capsula del tempo non c'è più.
- Il telefono di Ludo era sotto il corpo. È bloccato, ma sullo schermo si leggono le ultime notifiche:

<div class="phone">Gabri, 17:58: ti prego, non stasera. ne parliamo?<br>Mamma, 18:10: Ludo hai acceso la stufa?? Copriti<br>Alex, 18:31: Dobbiamo parlare del fondo. ADESSO.<br>Promemoria, 18:40: Cantina 18:45, ultima possibilità</div>

Ludo aveva un appuntamento in cantina alle 18:45. Non è scritto con chi.

## Prima del secondo
- **Perquisizione.** Zone: cucina e ingresso. Ci sono **3 cose** da trovare. Sette minuti. Chi trova dice «trovato».
- **Verbale.** Al tre ognuno indica chi sospetta di più; si scrive l'indicazione di ciascuno.

!g **Fatti accertati**
- Ludo è stato colpito in cantina tra le 18:48 e le 18:53, durante il blackout (18:47-19:03), da dietro, con il ferro da stiro preso in cima alle scale.
- Ludo aveva un appuntamento in cantina alle 18:45 («ultima possibilità»).
- La capsula del tempo è sparita dalla cantina.
- È stata una persona tra voi sei.

Ora ognuno legge la propria parte privata dell'Atto 1.
"""

PRIV["atto1"] = {}
PRIV["atto1"]["alex"] = """
## Il tuo messaggio
Il messaggio delle 18:31 l'hanno visto tutti. Una spiegazione vera: volevi sapere se il Fondo c'era ancora. Perché ti servono i soldi è il tuo segreto.

## Il Fondo
Il promemoria dice «ultima possibilità»: Ludo voleva dare un'ultima occasione a qualcuno. Alle 16:00, quando gli hai chiesto del Fondo, rideva. Con il Fondo c'è qualcosa che non va.

## Se ti accusano
Durante il blackout eri al piano di sopra con Vale. Per dirlo devi ammettere la perquisizione della camera di Ludo. Decidi tu quando.

!w **DEVI chiedere** entro la fine del primo, se non l'hai già fatto, a Fede: «Come facevi a sapere dov'era il quadro elettrico, dietro le giacche?»
"""
PRIV["atto1"]["vale"] = """
## Lo scontrino
In cucina potrebbe saltare fuori uno scontrino che ti riguarda. Una scusa possibile: le torte del discount le compri per la merenda dei dipendenti. Non hai l'obbligo di confessare.

## La lite delle 16:30
Adesso che sai dell'appuntamento delle 18:45, la frase di Ludo a Fede («o paghi, o lo dico in diretta») ha un altro peso. Puoi raccontarla quando vuoi: è vera.

!w **DEVI chiedere** entro la fine del primo, se non l'hai già fatto, a Dani: «Perché alle 19:40 eri in cantina?»
"""
PRIV["atto1"]["gabri"] = """
## La ciabatta bruciata
Se nell'ingresso salta fuori una ciabatta elettrica bruciata con attaccato l'alimentatore di una ring light, penseranno a te, e avranno ragione: il blackout l'hai causato tu, per sbaglio. Puoi negare, oppure ammettere il blackout e tenerti il segreto della canzone.

## Il tuo messaggio
Il messaggio delle 17:58 («ti prego, non stasera») l'hanno visto tutti. Se ti chiedono a cosa si riferiva, puoi inventare.

## Ricorda
Se ti chiedono direttamente se hai visto o sentito qualcuno durante il blackout, devi rispondere il vero.

!w **DEVI chiedere** entro la fine del primo, se non l'hai già fatto, a Fede: «Chi c'era con te all'ingresso durante il blackout?»
"""
PRIV["atto1"]["dani"] = """
## Un dettaglio del referto
Hai notato una cosa che non hai detto ad alta voce: **la mano destra di Ludo era chiusa a pugno ma vuota**, come se fino a un attimo prima stringesse qualcosa, forse un foglio, che poi gli è stato tolto. Puoi dirlo quando vuoi.

## Le 19:40
Ti chiederanno perché eri in cantina. La vaschetta è il tuo segreto: puoi dire che eri in cantina a prendere le patate. La porta della cantina, alle 19:40, era chiusa.

## Il biglietto del frigo
Se in cucina salta fuori un biglietto sul latte d'avena, guarderanno te. Non è tuo e non è la tua scrittura: tu scrivi sempre in stampatello, a matita. Dire che il latte d'avena ti fa schifo, però, per chi si dichiara vegan sarebbe strano.

!w **DEVI chiedere** entro la fine del primo, se non l'hai già fatto, ad Alex: «Di quale fondo volevi parlare con Ludo alle 18:31?»
"""
PRIV["atto1"]["fede"] = """
## Un ricordo che adesso torna
Con la testa sul quadro elettrico non l'avevi collegato. Ora ti torna in mente: **verso le 18:58, al buio, hai sentito cigolare la porta della cantina** (cigola da sempre). Qualcuno è salito e ti è passato accanto, a un metro, verso il salotto, con passi veloci e leggeri. Hai detto: «Ludo? Sei tu? Fammi luce.» Nessuna risposta. Avevi pensato che fosse Ludo che faceva lo scemo.

!w **DEVI raccontarlo a tutti** entro la fine del primo. Puoi evitare di dire quanto conosci la casa.

## Altri dettagli (puoi dirli quando vuoi)
- **I tonfi.** Verso le 18:51, mentre tastavi dietro le giacche in silenzio, hai sentito dei tonfi e poi una porta che sbatteva. Avevi pensato a qualcuno che inciampava al buio. Era la porta della cantina: senza il ferro da stiro si chiude da sola.
- L'interruttore generale era scattato per un sovraccarico, non l'aveva abbassato qualcuno: troppa roba attaccata a una presa. Il blackout non sembra organizzato da chi ha ucciso, che ne ha approfittato.
- Chi ti è passato accanto alle 18:58 sapeva di palo santo. Non dice molto: nel pomeriggio in salotto ci sono passati quasi tutti.
- Non sai più dove sia il tuo mazzo di chiavi con il portachiavi del Soccorso Alpino.
"""
PRIV["atto1"]["sasha"] = """
## Situazione
Sanno che è un omicidio e che è successo durante il blackout. Il promemoria «Cantina 18:45, ultima possibilità» non riporta il tuo nome.

Puoi suggerire una lettura: «Ultima possibilità sembra un ricatto. Alex, di che fondo volevi parlare alle 18:31?»

## Fede, adesso
Nell'Atto 1 Fede potrebbe ricordare che alle 18:58 qualcuno è salito dalla cantina ed è andato verso il salotto. Risposta pronta: «Avevo le cuffiette e gli occhi chiusi. Se è passato qualcuno, non l'ho notato.» Poi: «Fede, però, eri a un metro dalla porta della cantina, al buio. C'è stato anche un minuto in cui non imprecavi più: che facevi?»

## La capsula
È in salotto. Se la trovano nell'Atto 2, dentro mancherà la tua lettera. Storia possibile: «Ludo stamattina mi ha detto di averla tolta per leggerla in diretta. Magari l'ha fatto anche con altre.» È vero per Gabri. Questo lo sai solo tu.

## Se saltano fuori
- **La ciabatta bruciata**: indica Gabri. Un blackout casuale proprio mentre Ludo era in cantina.
- **Il biglietto del latte d'avena**: è tuo. Se qualcuno dice che è di Dani, non correggere.
- **La mano vuota di Ludo**: «Avrà avuto in mano il telefono.» Era sotto il corpo, ma non tutti ci arrivano.
"""

# ---------------------------------------------------------------------------
# ATTO 2
# ---------------------------------------------------------------------------
ATTO2_SHARED = """
Arriva il secondo. Sono quasi le dieci. A mezzanotte Ludo avrebbe aperto la capsula in diretta; adesso la capsula è da qualche parte in questa casa.

## Novità
- Nella camera di Ludo lo zaino del podcast è sul letto. Sulla scrivania la polvere è stata spostata e i cassetti sono chiusi male. **Durante la serata qualcuno ha frugato nella camera di Ludo.**
- Chi ha colpito Ludo ha dovuto risalire dalla cantina al buio, probabilmente con la capsula, e passare dall'ingresso.

## Prima del dolce
- **Perquisizione.** Zone: salotto e zona notte (solo spazi comuni, niente valigie). Ci sono **3 cose** da trovare. Sette minuti. In salotto e in zona notte potreste trovare un foglio con l'etichetta «Atto 3»: dite «trovato, è dell'Atto 3» e rimettetelo dov'era, chiuso.
- **Verbale.**

!g **Fatti accertati.** Restano validi quelli dell'Atto 1. Si aggiungono:
- Durante la serata qualcuno ha frugato nella camera di Ludo.
- Chi ha ucciso ha agito senza complici.

Ora ognuno legge la propria parte privata dell'Atto 2.
"""

PRIV["atto2"] = {}
PRIV["atto2"]["alex"] = """
## Se trovano la capsula
Dentro c'è la tua lettera del 2016, quella del record a Flappy Bird. Puoi leggerla tu ad alta voce.

## Il Fondo
Se nella capsula c'è ancora la busta con le dodici parole, non si capisce perché alle 16:00 Ludo ridesse del Fondo.

## La camera di Ludo
Adesso tutti sanno che qualcuno ha frugato nella camera di Ludo. Eravate tu e Vale. Puoi ammetterlo: è anche il tuo alibi. Su BaitBot puoi continuare a tacere.

!w **DEVI chiedere** entro la fine del secondo, se non l'hai già fatto, a Gabri: «Cosa hai fatto tra le 18:47 e le 19:03?»
"""
PRIV["atto2"]["vale"] = """
## Un ricordo preciso
Alle 19:05, entrando in salotto, **lo sportello della stufa era socchiuso, il fuoco era molto vivo e dalla griglia uscivano pezzetti di carta bruciata**, come quando si accende la stufa con il giornale. Sasha era sul tappeto, a mezzo metro. Sul momento non ci hai fatto caso.

## La camera di Ludo
Adesso tutti sanno che qualcuno ha frugato nella camera di Ludo. Eravate tu e Alex. Puoi ammetterlo quando vuoi: è il vostro alibi.

!w **DEVI chiedere** entro la fine del secondo, se non l'hai già fatto, a Sasha: «Alle 19:05 dalla stufa usciva carta bruciata. Avevi appena messo dentro qualcosa?»
"""
PRIV["atto2"]["gabri"] = """
## I soli di Sasha
A settembre Sasha ti ha regalato una tazza dello studio Respira. Il logo è **un piccolo sole disegnato a mano**. «L'ho disegnato io. Disegno soli dappertutto da quando ho dieci anni», ti ha detto. Puoi raccontarlo a chi vuoi.

## La tua lettera
Se trovano la capsula, la tua lettera non ci sarà. Ludo l'aveva tolta: te l'ha detto lui alle 17:40.

!w **Obbligo.** Se qualcuno ti chiede direttamente se hai lasciato la camera durante il blackout, devi rispondere di sì.

!w **DEVI chiedere** entro la fine del secondo, se non l'hai già fatto, a Dani: «Eri in cucina alle 18:53?»
"""
PRIV["atto2"]["dani"] = """
!w **DEVI raccontare a tutti** entro la fine del secondo, se non l'hai già fatto (puoi tacere sullo speck e dire che eri in cucina a bere):
- «Dalle 18:50 fino al ritorno della luce ho sentito Fede imprecare all'ingresso, quasi senza pause. Solo verso le 18:51 c'è stato un minuto di silenzio.»
- «Verso le 18:53, in cucina, al buio, qualcuno con una luce fioca ad anello puntata sul pavimento è arrivato dal salotto e mi è venuto addosso. Profumava di vaniglia.»

## La vaschetta
Se in salotto salta fuori una vaschetta di speck vuota, è tua. Puoi provare a dire che era di Ludo.

## Se trovano la capsula
Dentro c'è la tua lettera del 2016, scritta a matita in stampatello: il vaso di nonna Pina e il gatto Brontolo.
"""
PRIV["atto2"]["fede"] = """
## La stufa
Prima di cena hai aggiunto un ciocco nella stufa del salotto. Dietro la griglia c'era un pezzo di carta non bruciato del tutto, incastrato e troppo caldo per prenderlo. Puoi dirlo quando vuoi. Nel gioco quel pezzo di carta è un foglio nascosto in salotto, che si cerca al dolce: la stufa vera non si apre.

## Se trovano il mazzo di chiavi
Con il portachiavi del Soccorso Alpino: è tuo. Ludo te l'aveva dato nel 2016 per le emergenze, ed è vero. Sulla chiave della cassetta della posta puoi inventare.

## Il 2016
Ripensandoci: la busta del Fondo era verde, con un piccolo sole disegnato sopra. Le parole non le scrisse Ludo, che aveva una scrittura orrenda: Ludo le dettava ridendo e un'altra persona scriveva, mentre gli altri ballavano «Andiamo a comandare». Chi fosse non lo ricordi.

!w **DEVI chiedere** entro la fine del secondo, se non l'hai già fatto, a Sasha: «Alle 18:58 hai sentito qualcuno entrare in salotto?»
"""
PRIV["atto2"]["sasha"] = """
## La capsula
Dentro ci sono le lettere di Alex, Dani, Vale, Fede e Ludo, e la busta verde con le dodici parole, scritte da te nel 2016 in verde con i tuoi soli. Mancano la tua lettera (bruciata) e quella di Gabri (nella camera di Ludo).

## Come difenderti
- «La mia lettera l'aveva tolta Ludo, come quella di Gabri. Voleva leggerle in diretta.»
- Se notano che la busta verde ha lo stesso verde e gli stessi soli del biglietto sul frigo, ammettilo con naturalezza: «Le parole nel 2016 le ho scritte io, avevo la scrittura più leggibile. Ludo dettava, eravamo tutti lì.» Nessuno sa ancora che il Fondo è vuoto. Se se ne parla, chiedi: «Allora stanotte lo dividiamo?»
- Se Vale parla della carta bruciata nella stufa: «Ho messo un ciocco e due fogli di giornale per riaccenderla. Faceva freddo.»

## Se saltano fuori
- **La vaschetta di speck**: è di Dani. Lascia che se ne accorgano da soli.
- **Il mazzo di chiavi**: è di Fede. «Fede ha le chiavi della baita? Allora poteva entrare e uscire quando voleva, anche dalla cantina.»
- **Chi ha frugato nella camera di Ludo**: «Cercavate la capsula. Magari l'avete trovata, in cantina.»
"""

# ---------------------------------------------------------------------------
# ATTO 3
# ---------------------------------------------------------------------------
ATTO3_SHARED = """
Arriva il dolce. Fra poco sarebbe stata mezzanotte.

## Il telefono di Ludo
Il telefono è sul tavolo, bloccato da un PIN di sei cifre. Ludo usava sempre una data, nel formato giorno, mese, anno a due cifre. In un'intervista aveva detto che il suo PIN era «la notte in cui ho scritto la mia prima canzone».

Chi pensa di avere il PIN lo prova. Dopo tre errori la stessa persona aspetta due minuti. Chi lo sblocca legge a tutti quello che trova.

<div data-w="pin" data-label="Il telefono di Ludo: inserisci il PIN"></div>

## Prima del voto
- **Perquisizione.** Zone: zona notte e salotto. Ci sono **2 fogli** da trovare. La stufa vera non si apre: quello che serve è nascosto nella stanza. Sette minuti. Quello che si trova va sul tavolo prima delle arringhe.
- **Verbale.**
- **Arringhe.** Un minuto a testa.
- **Voto.** Schede compilate, piegate, nella ciotola. Poi si apre la busta finale.

Ora ognuno legge la propria parte privata dell'Atto 3.
"""

PHONE = """
<div class="phone"><b>Portafoglio: «Fondo Banda»</b><br>Saldo: 0,00000000 BTC<br>Ultimo movimento: 14/11/2021, 03:12<br>Inviati 0,82 BTC (circa 45.000 euro in quel momento) a un indirizzo sconosciuto</div>

<div class="phone"><b>Nota vocale: «Diretta mezzanotte, finale»</b><br>30/12/2026, 18:20, trascrizione automatica</div>

> «Allora, il finale. Il Fondo della Banda è vuoto. Da cinque anni. Qualcuno ha fregato tutti e sette. Le parole le ha scritte una persona sola, quella sera, con la penna verde e i soletti accanto ai numeri. Me lo ricordo bene, io dettavo e ridevo. Stamattina ho letto la sua lettera nella capsula: lo ammette. Ha fatto una foto alle parole, a diciassette anni. Alle 18:45 ho dato appuntamento in cantina a quella persona. O restituisce tutto, o a mezzanotte lo sanno trecentomila persone.»

<div class="phone"><b>Galleria: ultima foto</b><br>30/12/2026, 09:14</div>

La capsula aperta su uno scaffale della cantina. Si leggono i nomi su **sette buste bianche**, Alex, Dani, Fede, Gabri, Ludo, Sasha e Vale, e c'è **una busta verde**. Stamattina le lettere c'erano tutte.
"""

PRIV["atto3"] = {}
PRIV["atto3"]["alex"] = """
!w **DEVI dire a tutti** entro la fine del dolce, se non l'hai già fatto, dov'eri durante il blackout: con Vale nella camera di Ludo, dalle 18:45 alle 19:04, a cercare la capsula. Su BaitBot puoi continuare a tacere.

## Un ricordo del 2016
La tua lettera del 2016 l'hai scritta con una penna verde che ti aveva prestato Sasha, che quella sera la faceva girare per il tavolo. **Sasha scriveva solo in verde.**

## Il 2021
Ad aprile 2021 Sasha ti aveva chiesto 200 euro in prestito per arrivare a fine mese. A dicembre dello stesso anno ti ha detto che lasciava la consulenza per aprire uno studio suo, con un prestito di famiglia.
"""
PRIV["atto3"]["vale"] = """
!w **DEVI confermare**, se non l'hai già fatto, che durante il blackout eravate in camera di Ludo tu e Alex, dalle 18:45 alle 19:04. Sullo scontrino puoi continuare a tacere.

## Un ricordo di oggi pomeriggio
Alle 17:50, dal salotto, attraverso la porta aperta della cucina, **hai visto Sasha scrivere qualcosa su un foglietto appoggiato al frigo, con una penna verde.**
"""
PRIV["atto3"]["gabri"] = """
## Adesso ricordi meglio
Alle 18:54, ripassando dal salotto per tornare in camera, hai alzato la ring light e hai illuminato il tappeto davanti alla stufa: c'era solo un cuscino da meditazione vuoto, con **un paio di cuffiette appoggiate sopra**. Sul tappeto e sul divano non c'era nessuno.

!w **DEVI raccontarlo a tutti** entro la fine del dolce. Puoi continuare a tacere sulla canzone e, se vuoi, su chi ha causato il blackout.
"""
PRIV["atto3"]["dani"] = """
## Un ragionamento
Chi ha colpito Ludo verso le 18:51 si è ritrovato in cantina con un corpo, al buio, e poi ha dovuto risalire dall'ingresso. Fede all'ingresso ha imprecato quasi senza sosta: un minuto di silenzio non basta per scendere, colpire due volte, sistemare la scena e risalire. E chi è risalito alle 18:58, secondo Fede, gli è passato accanto.

## Il biglietto del latte d'avena
Non è tuo. Puoi dirlo chiaramente, anche se per chi si dichiara vegan dire che il latte d'avena fa schifo è un problema.

!w **DEVI chiedere** entro la fine del dolce, se non l'hai già fatto, a Sasha: «Con che penna scrivi di solito?»
"""
PRIV["atto3"]["fede"] = """
## Un ricordo
Chi ti è passato accanto alle 18:58 respirava forte, come dopo uno sforzo, e portava qualcosa che faceva **rumore di latta**, come un coperchio che sbatte.

## Un ragionamento
Chi è risalito dalla cantina alle 18:58 è andato in salotto. Secondo il suo stesso racconto, in salotto a quell'ora c'era solo Sasha.
"""
PRIV["atto3"]["sasha"] = """
## Cosa sta per uscire
Il telefono di Ludo contiene una nota vocale sul Fondo vuoto e su chi ha scritto le parole. In salotto potrebbe saltare fuori un pezzo della tua lettera: inchiostro verde e mezzo sole.

## Come difenderti
- «Le parole nel 2016 le ho scritte io. Ma la busta è rimasta aperta sul tavolo per ore e chiunque poteva fotografarle. La nota dice chi le ha scritte, non chi le ha usate.»
- «Il foglio bruciato? Chi ha ucciso Ludo ha bruciato la mia lettera per incastrarmi. Chi cercava la capsula? Alex e Vale frugavano nella camera di Ludo.»
- «Ad Alex servivano soldi. Il messaggio delle 18:31 parlava del Fondo.»
- Se Gabri dice che il salotto era vuoto: «Ero al bagno di sopra, qualche minuto.» Se Fede dice che chi è salito dalla cantina andava verso il salotto: «Avevo le cuffie, poteva passare chiunque.»

## L'arringa
Accusa qualcuno con decisione e scrivi quel nome sulla tua scheda. Ricorda la missione del frammento: se è sul tavolo, hai tempo fino alla Rivelazione, ma durante perquisizione e voto i reperti sono nella ciotola e non si toccano.
"""

# ---------------------------------------------------------------------------
# FINALE
# ---------------------------------------------------------------------------
FINALE_SHARED = """
È mezzanotte. La diretta di Scheletri non è mai partita.

!w **Prima di tutto** prendete le schede dalla ciotola, leggetele ad alta voce una per una e contate i voti. Poi aprite la soluzione.

<div data-w="reveal"></div>
"""

FINALE_REVEAL = """
<p class="big">Ha ucciso Ludo:<br>Sasha Moretti</p>

Sasha, adesso puoi confessare. Poi qualcun altro legga il resto.

## Il movente
Nel 2016 fu Sasha a creare il portafoglio del Fondo e a scrivere le dodici parole, con la penna verde e i soli accanto ai numeri. Prima di chiudere la busta le fotografò, e lo confessò nella propria lettera per la capsula.

Il 14 novembre 2021, con un burnout e molti debiti, Sasha svuotò il Fondo: 0,82 Bitcoin, circa 45.000 euro. Con quei soldi aprì lo studio Respira, raccontandolo come un prestito di famiglia. A dicembre Ludo trovò il portafoglio vuoto, si ricordò della penna verde, aprì la capsula in anticipo, lesse la lettera e diede a Sasha un ultimatum: alle 18:45 in cantina.

## Come è andata
- 17:50. Sasha attacca al frigo il biglietto sul latte d'avena, in verde, con un sole al posto della firma. Vale vede la scena dal salotto, attraverso la porta aperta.
- 18:46. Sasha passa dall'ingresso (in quel momento Fede è nel bagno del piano terra) e scende in cantina. Ludo ha la capsula aperta e la lettera di Sasha in mano.
- 18:47. Blackout, causato per sbaglio da Gabri con la ciabatta sovraccarica. Ludo e Sasha discutono al buio.
- 18:51 circa. Ludo si gira per risalire. Sasha prende il ferro da stiro in cima alle scale e lo colpisce due volte. Ludo cade. Il cuore si ferma alle 18:53. La porta, senza più il fermo, sbatte e si chiude. (Nello stesso minuto Fede, in silenzio, tasta dietro le giacche in piedi sulla panca: sente i tonfi e la porta, e pensa a qualcuno che inciampa.)
- Dalle 18:52 alle 18:57. Sasha sistema la scena come una caduta, toglie la propria lettera dalla mano di Ludo (la mano vuota notata da Dani) e prende la capsula. Intanto Gabri attraversa due volte il salotto vuoto.
- 18:58. Sasha risale, la porta cigola, passa accanto a Fede al buio senza rispondere. La latta sbatte.
- 18:59. In salotto la lettera finisce nella stufa (il pezzo rimasto dietro la griglia, la carta bruciata vista da Vale) e la capsula in un nascondiglio.
- 19:00. Sasha si siede sul tappeto. Alle 19:05 Vale scende e vede Sasha «meditare»: quello che Vale ha visto vale per le 19:05, non per le 18:51.

## Le prove
- **L'ora.** Smartwatch alle 18:53, blackout dalle 18:47 alle 19:03: il delitto avviene al buio.
- **Gli alibi degli innocenti.** Alex e Vale erano insieme nella camera di Ludo (e conoscevano la scaletta prima che venisse trovata). Gabri e Dani si scontrano in cucina alle 18:53. Fede impreca all'ingresso per quasi tutto il blackout, e lo sentono sia Dani sia Gabri; un minuto di silenzio non basta per il delitto, e chi risale alle 18:58 passa accanto a Fede.
- **L'alibi di Sasha non regge.** Alle 18:54 Gabri vede il salotto vuoto, con le cuffiette sul cuscino. Alle 18:58 qualcuno sale dalla cantina e va in salotto (Fede). Alle 19:05 dalla stufa esce carta bruciata (Vale), e dietro la griglia resta un pezzo di carta (Fede).
- **La scrittura.** Il biglietto del frigo, la busta verde e il frammento bruciato hanno lo stesso inchiostro verde e gli stessi soli. I soli sono di Sasha (la tazza di Respira, Gabri), la penna verde era di Sasha (Alex), e Vale ha visto Sasha scrivere il biglietto.
- **Il movente.** Il telefono di Ludo (PIN 140816, la notte in cui scrisse «Neve a dicembre», come dice la sua lettera nella capsula): Fondo vuoto dal 2021, appuntamento alle 18:45 con chi aveva scritto le parole. La foto delle 9:14 mostra sette lettere. Quella di Gabri era nella camera di Ludo. Quella di Sasha era nella stufa.

## I segreti degli altri (per le missioni)
Per i punti basta aver scritto la sostanza.

- **Alex**: BaitBot non è un'intelligenza artificiale. Risponde Alex, e di notte il cugino Ivano.
- **Dani**: non è vegan, mangia carne di nascosto (lo speck travestito da tofu).
- **Gabri**: «Neve a dicembre» l'ha scritta Ludo. (Il blackout causato da Gabri non basta per la missione di Dani.)
- **Vale**: la Torta della Nonna premiata è quella surgelata del discount.
- **Fede**: da tre inverni vive di nascosto in questa baita.
- **Il biglietto del latte d'avena** l'ha scritto Sasha.

## Il conteggio
- **Scheda di voto.** +3 a chi ha accusato Sasha. +2 a chi ha indicato il movente (il Fondo svuotato, scoperto da Ludo). +1 per ogni prova o passaggio giusto, fino a tre: l'alibi della meditazione che non regge; la lettera bruciata nella stufa; la busta verde, il biglietto e il frammento con la stessa scrittura e i soli; l'appuntamento delle 18:45 in cantina; i colpi con il ferro durante il blackout e la risalita alle 18:58 con la capsula.
- **Sasha** non prende punti dalla propria scheda: conta il nome che ci ha scritto per la sua missione.
- **Missioni.** A turno ognuno legge le proprie e dichiara quali ha completato. Valgono i criteri scritti nella missione. Verbale, schede e oggetti sono sul tavolo.
- **Spareggio.** A parità vince chi ha indicato Sasha in più capitoli del verbale; poi chi ha più prove giuste; poi ex aequo.

## Dopo
- **Alex** fa la demo il 7 gennaio. Ivano risponde in maiuscolo, gli investitori la trovano una scelta di stile e firmano.
- **Dani** perde lo sponsor vegano e ne trova uno di salumi in una settimana.
- **Gabri** cede i diritti di «Neve a dicembre» alla famiglia di Ludo. Sul disco ora c'è scritto: testo e musica di Ludovico Zanardi.
- **Vale** smette di comprare torte surgelate e prova la ricetta di nonna Pina, trovata in cantina dietro i barattoli. Il sabato la coda è più corta.
- **Fede** riceve dalla madre di Ludo un contratto d'affitto per la baita: un euro al mese, in cambio della manutenzione.
- **Sasha** scende a valle all'alba, sul gatto delle nevi, con i carabinieri.
- **Ludo** aveva scritto la canzone, così dice la sua lettera, «per una persona di questa stanza». Non ha mai detto per chi.
"""

# ---------------------------------------------------------------------------
# REPERTI (oggetti con cartellino)
# ---------------------------------------------------------------------------
REPERTI = {
    "O1": {"atto": "atto1", "title": "Reperto: la ciabatta bruciata", "html": """
Una ciabatta elettrica nascosta nell'ingresso. Una delle prese è annerita e mezza sciolta e puzza ancora di plastica bruciata. La spina della ciabatta è stata tolta dal muro, ma nelle prese c'è ancora tutto attaccato: un phon, una piastra per capelli, una stufetta elettrica e **l'alimentatore di una ring light**, con il cavo che penzola senza la lampada.

Il blackout delle 18:47 è partito da qui. Chi ha sovraccaricato la presa ha poi nascosto la ciabatta.

Entro l'arrivo del secondo l'oggetto va sul tavolo.
"""},
    "O2": {"atto": "atto2", "title": "Reperto: la capsula del tempo", "html": """
È la capsula del tempo: la scatola di latta dei biscotti, con il coperchio scritto a pennarello, «BANDA DELLA BAITA, NON APRIRE FINO AL 30/12/2026».

Era in cantina; qualcuno l'ha nascosta in salotto. Il nastro adesivo del 2016 era già stato tagliato, con un taglio netto.

Dentro ci sono i fogli **D3** e **D4**. Aprili e leggili. Conta le lettere: nel 2016 eravate in sette.

Entro l'arrivo del dolce scatola e fogli vanno sul tavolo.
"""},
    "O3": {"atto": "atto2", "title": "Reperto: il mazzo di chiavi", "html": """
Un mazzo di chiavi con un portachiavi rosso del **Soccorso Alpino**. Una chiave è uguale a quella della porta della baita: una copia, consumata dall'uso.

Nel pomeriggio Ludo aveva detto che della baita esistono solo due chiavi, la sua e quella di sua madre.

Sul mazzo c'è anche una chiave piccola con un'etichetta scritta a mano: **«cassetta posta baita»**.

Entro l'arrivo del dolce l'oggetto va sul tavolo.
"""},
    "O4": {"atto": "atto2", "title": "Reperto: la vaschetta", "html": """
Una vaschetta vuota di **speck dell'Alto Adige, 500 grammi**. Resta solo un pezzetto di cotenna. Era sotto un cuscino del salotto, con dentro la pellicola appallottolata.

Sul fondo ci sono impronte di dita unte. Insieme c'era un pezzo di stagnola con scritto a pennarello **«TOFU AFFUMICATO»**.

Per la cena di stasera nessuno ha comprato speck.

Entro l'arrivo del dolce l'oggetto va sul tavolo.
"""},
}
