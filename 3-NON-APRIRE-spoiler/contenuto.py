# -*- coding: utf-8 -*-
"""
NEVE ROSSA - contenuti di gioco IN CHIARO (SPOILER TOTALE).
Markup leggero (convertito da genera.py):
  # Titolo -> h2      ## Sottotitolo -> h3      - voce -> elenco      > citazione
  !! box verde       !w box rosso              !g box oro            ---  riga
  **grassetto**  *corsivo*      righe che iniziano con <  -> HTML grezzo
Versione 8 (correzioni dopo la sesta simulazione): vedi changelog-correzioni.md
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
    "alex": "Un'app per i rifugi e un incontro con gli investitori il 7 gennaio.",
    "dani": "Anestesia a Padova, ricette vegetali su Instagram.",
    "gabri": "Video su Instagram, una canzone in classifica.",
    "sasha": "Uno studio di yoga a Milano, aperto sei giorni su sette.",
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
- **Chi è innocente** può mentire solo sul proprio segreto. Su quello che ha visto, sentito o toccato riguardo agli altri può tacere finché nessuno glielo chiede, ma se glielo chiedono direttamente risponde il vero. «Hai sentito passare qualcuno?» è una domanda diretta, «Sai qualcosa?» no. Sul proprio segreto può anche rispondere «non te lo dico».
- **Se la verità su un altro tira in ballo anche te**: di' chi o che cosa hai visto, e inventa solo il motivo per cui eri lì. Esempio: rubavi la marmellata e hai visto qualcuno in cucina. Di' chi hai visto, la marmellata no.
- **Chi è colpevole** può mentire su tutto.
- Le bugie valgono per la storia. Su nascondigli, regole e punteggio nessuno mente, nemmeno chi è colpevole.
- Il posto dove un oggetto è stato nascosto stasera non è un indizio: conta solo quello che dicono i testi.

## Il personaggio
- Ognuno pesca una busta a caso. Dentro ci sono il nome del personaggio, un codice e un badge.
- Il codice si inserisce nell'app (nella versione su carta: si prende il pacchetto con la lettera indicata). Non mostrarlo a nessuno.

## Nascondigli, prima del Prologo
- Il sacchetto con le cose da nascondere sta in salotto. Dentro ci sono **8 pezzi**: 4 oggetti e 4 fogli piegati (D1, D2, D5, D6). I fogli D3 e D4 sono già dentro la scatola di latta.
- La scheda del personaggio dice a ognuno che cosa prendere (una o due cose), in quale zona nasconderlo e in quale turno.
- I fogli D5 e D6 si prendono subito, ma chi li ha li tiene in tasca, chiusi, e li nasconde solo mentre si sparecchia il secondo.
- Due turni da tre persone, in zone diverse, tre minuti per turno. Si va al sacchetto uno alla volta, si prende solo il proprio e non si commenta. Dopo il turno 1 devono restare 3 pezzi, dopo il turno 2 nessuno.
- Quali oggetti ci sono non è un segreto. Sono segreti **il posto** dove li nascondi e **il contenuto dei fogli**, che restano chiusi.
- Turno 1: chi non nasconde aspetta nell'ingresso, rivolto verso la porta di casa (o fuori sulla porta). Turno 2: chi non nasconde aspetta in cucina con la porta chiusa. Meglio con un po' di musica.
- Un nascondiglio deve essere a vista o quasi, trovabile in due o tre minuti senza spostare mobili. Mai vicino a stufe, camini, candele, forni, prese elettriche o balconi, mai in valigie o borse.

## Capitoli e domande
- Prologo con l'aperitivo, Atto 1 con il primo, Atto 2 con il secondo, Atto 3 con il dolce. Poi voto e Rivelazione.
- «DEVI dire»: va detto entro la fine della portata, o nel momento scritto sul foglio. Se l'hai già detto, è fatto.
- «Una domanda per te»: è un suggerimento. Se l'ha già fatta qualcuno, saltala o fanne un'altra.
- La stessa domanda non si ripete alla stessa persona nello stesso capitolo: «già detto».
- Le informazioni si riferiscono a voce. Lo schermo o il foglio privato non si mostrano.

## Perquisizioni
- In ogni atto il testo indica le zone e quante cose ci sono. Si cerca per 7 minuti (4 nell'Atto 3), tra una portata e l'altra.
- Chi trova qualcosa dice subito «trovato» e l'etichetta (per esempio «D2» o «O1»). Finita la ricerca lo legge a tutti ad alta voce e lo mette sul tavolo.
- Chi ha nascosto qualcosa può cercare, ma non tocca e non indica il proprio nascondiglio. Se a tempo scaduto il suo oggetto non è stato annunciato, guida la ricerca con «acqua, fuochino, fuoco».
- Si cerca a vista, senza spostare mobili. Stufe, camini e forni non si aprono mai.
- Un oggetto con l'etichetta di un atto successivo: si dice «trovato, è dell'Atto N» e si rimette dov'era, chiuso.
- Oggetti con cartellino: il codice si inserisce nell'app, sezione Reperti (nella versione su carta il foglio del reperto è attaccato all'oggetto). Non inserire il codice di un oggetto che hai nascosto tu.

## Prendere un reperto dal tavolo
- Una missione può chiedere di far sparire un reperto dal tavolo. Può farlo solo chi ha quella missione, e solo quando il reperto è già sul tavolo.
- Durante le perquisizioni e mentre si compilano le schede di voto i reperti stanno tutti al centro del tavolo, nella ciotola o accanto se sono grandi, e nessuno li tocca.
- Chi vede qualcuno prendere un reperto lo dice subito ad alta voce: il reperto torna sul tavolo e quella missione è fallita. Contestazioni più tarde non valgono.

## Il verbale
- Alla fine del Prologo, dell'Atto 1 e dell'Atto 2, prima della portata successiva, si compila il verbale (foglio stampato). Nell'Atto 3 no: si passa alle arringhe. Al tre ognuno indica con il dito la persona che sospetta di più. Si scrivono l'indicazione di ciascuno e il nome più indicato (a pari merito, tutti).

## Voto
- Dopo il dolce, fino a un minuto di arringa a testa: chi accusi e perché. Non ripetere le prove già dette da altri. Poi ognuno compila la scheda di voto: chi è colpevole (+3), il movente (+2), fino a tre prove (+1 ciascuna). Una prova è un oggetto, un orario o una testimonianza che porta a quella persona. Sul retro le risposte richieste dalle missioni, che sono nel foglio privato del Prologo: tenetelo da parte.
- Anche chi è colpevole compila la scheda, così nessuno se ne accorge, ma ci scrive la persona che ha cercato di far accusare. Non prende punti dalla scheda né dal verbale, solo dalle proprie missioni.

## Punti
- Si contano la scheda di voto, il verbale e le missioni (sono nella parte privata del Prologo). Ognuno legge le proprie e dichiara quali ha completato.
- **Fiuto**: +1 se hai indicato la persona colpevole nel verbale dell'Atto 1, +1 se l'hai indicata in quello dell'Atto 2.
- **Ammettere un segreto** vuol dire dirlo tu, con parole tue. Se lo dice un altro e tu neghi, scherzi o cambi discorso, non l'hai ammesso. Un segreto scritto giusto a metà vale 1 punto invece di 2. Nei casi dubbi decide il tavolo.
- Il proprio segreto si può confessare quando si vuole: costa solo i punti della missione. Chi è colpevole, se vuole confessare, aspetta che tutte le schede siano nella ciotola.
- A pari punti si vince insieme.

## Altro
- Chi ha ucciso ha agito senza complici. Nessuno è entrato da fuori.
- Telefono scarico: usate quello di un'altra persona, premete «Ricomincia», inserite il vostro codice e le parole d'ordine delle buste già aperte.
"""

HOWTO = """
## Scaletta (circa quattro ore e mezza)
- **Arrivo, 15 minuti.** Si leggono le regole essenziali (il riquadro in cima alle Regole).
- **Estrazione, 10 minuti.** Sei buste uguali, mescolate. Ognuno ne pesca una, si apparta e apre la propria scheda.
- **Nascondigli, 10 minuti.** Due turni da tre persone.
- **Aperitivo, Prologo, 40 minuti.** Busta del Prologo, lettura, parti private, presentazioni, un giro ordinato di domande, verbale.
- **Primo, Atto 1, 50 minuti.** Busta, lettura, parti private. Prima del secondo: perquisizione e verbale.
- **Secondo, Atto 2, 45 minuti.** Come sopra. Mentre si sparecchia, chi ha in tasca D5 o D6 li nasconde.
- **Dolce, Atto 3, 45 minuti.** Busta, lettura, telefono, parti private, perquisizione breve.
- **Arringhe e voto, 15 minuti.** Fino a un minuto a testa, poi le schede nella ciotola.
- **Rivelazione e punti, 25 minuti.**

Gli orari della storia (18:47, 19:40…) non coincidono con l'ora vera.
"""

# ---------------------------------------------------------------------------
# SCHEDE BASE (si aprono col codice, prima del Prologo: nessun riferimento al delitto)
# ---------------------------------------------------------------------------
HIDE_RULES = """
!g **Come si nasconde.** Due turni da tre persone, tre minuti per turno. Nel turno 1 chi non nasconde aspetta nell'ingresso rivolto verso la porta di casa; nel turno 2 aspetta in cucina con la porta chiusa. Prendi dal sacchetto solo le cose indicate qui sopra. I fogli piegati non si aprono. Il posto deve essere a vista o quasi, trovabile in due o tre minuti senza spostare mobili. Mai vicino a stufe, camini, candele, forni, prese elettriche o balconi, mai in valigie o borse. Ricordati il punto: se a tempo scaduto nessuno ha detto «trovato», guiderai la ricerca. Quello che nascondi non è una prova del delitto contro di te.
"""

BASE = {}

BASE["alex"] = """
## Chi sei (da leggere ad alta voce alle presentazioni)
> «Alex Ruggeri. Dal 2022 ho un'azienda, Baitly: prenoti un rifugio e ti risponde BaitBot, la nostra intelligenza artificiale, anche alle tre di notte. Soprattutto alle tre di notte. Il 7 gennaio la presento a un fondo di Milano. Se qualcuno vuole investire prima, ho qui un foglio.»

## Cosa indossare
Il badge con il nome. Se vuoi, un cordino porta badge al collo. Tieni il telefono in mano e ogni tanto controllalo.

## Da nascondere (turno 1)
I fogli piegati **D1** e **D2**, entrambi **in cucina**, in due punti diversi: in un pensile, in dispensa dietro un pacco di pasta, in un cassetto che stasera non serve. Se mangiate in cucina, scegli i punti più lontani dal tavolo. Niente forno, frigorifero o piano cottura.
""" + HIDE_RULES

BASE["dani"] = """
## Chi sei (da leggere ad alta voce alle presentazioni)
> «Dani. Mi sto specializzando in anestesia a Padova, quindi se vi addormentate mentre parlo lo prendo come un complimento. Curo una pagina di ricette vegetali, @dani.verde, quarantamila persone. No, la carne non mi manca. Me lo chiedono tutti.»

## Cosa indossare
Il badge con il nome. Se vuoi, una penna nel taschino.

## Da nascondere (turno 2)
L'oggetto **O1** (ciabatta elettrica con cartellino) **nell'ingresso**: dentro uno stivale della scarpiera, dietro le giacche appese lontano dal quadro elettrico, in un cesto. Se la casa non ha un vero ingresso, vicino alla porta di casa.
""" + HIDE_RULES

BASE["gabri"] = """
## Chi sei (da leggere ad alta voce alle presentazioni)
> «Ciao a tutti, sono Gabri Lanza! Quella voce che avete sentito in ogni supermercato è la mia: "Neve a dicembre", trenta milioni di ascolti e Sanremo Giovani. Se sentite vaniglia sono le mie candele. Se non vedete più niente è la ring light.»

## Cosa indossare
Il badge con il nome. Se vuoi, occhiali da sole in testa anche in casa.

## Da nascondere (turno 1)
Gli oggetti **O2** (scatola di latta con cartellino; dentro devono esserci i fogli piegati D3 e D4, se mancano mettili tu senza aprirli) e **O4** (vaschetta vuota con cartellino), entrambi **in salotto**, in due punti diversi: sotto il divano, dietro un cuscino, dietro una tenda, in fondo alla libreria. Lontano dalla stufa o dal camino.
""" + HIDE_RULES

BASE["sasha"] = """
## Chi sei (da leggere ad alta voce alle presentazioni)
> «Sasha. Lavoravo in consulenza a Milano e dormivo quattro ore a notte, poi ho detto basta. Dal 2022 ho uno studio di yoga, si chiama Respira. Oggi pomeriggio il palo santo in salotto l'ho acceso io. Se dà fastidio a qualcuno, lo dica adesso. Oppure respiri.»

## Cosa indossare
Il badge con il nome. Se vuoi, un braccialetto di perline o una sciarpa morbida. Parla piano.

## Da nascondere (turno 2)
L'oggetto **O3** (mazzo di chiavi con cartellino) **in zona notte**: nella tasca di una giacca appesa che nessuno userà stasera, in un cassetto vuoto del bagno, dentro una scarpa in una camera. Se la casa è su un piano solo, in bagno.
""" + HIDE_RULES

BASE["vale"] = """
## Chi sei (da leggere ad alta voce alle presentazioni)
> «Vale Bonetti, pasticceria Dolce Vale, Bergamo Alta, aperta nel 2022. La mia Torta della Nonna è stata premiata come miglior torta della Lombardia e il sabato c'è la coda dalle sette. La ricetta non ve la do. Nemmeno a Natale. Ci avete già provato.»

## Cosa indossare
Il badge con il nome. Se vuoi, un canovaccio sulla spalla.

## Da nascondere (più tardi)
Nel **turno 1** prendi dal sacchetto il foglio piegato **D5** e tienilo in tasca, chiuso. Lo nascondi **mentre si sparecchia il secondo**, prima del dolce, **in zona notte** (camere, bagno di sopra, corridoio): sotto un cuscino, sopra un comodino sotto un libro, in un cassetto vuoto. Se la casa è su un piano solo, nel corridoio o in bagno. Te lo ricorderà il foglio dell'Atto 2.
""" + HIDE_RULES

BASE["fede"] = """
## Chi sei (da leggere ad alta voce alle presentazioni)
> «Fede. Dopo il liceo siete andati via tutti, io no: vivo in valle. Insegno ai bambini a sciare, cioè a cadere bene, e faccio i turni con il Soccorso Alpino. Non parlo tanto. Se vi serve qualcosa in casa chiedete, che a occhio mi oriento.»

## Cosa indossare
Il badge con il nome. Se vuoi, un berretto di lana o una torcia frontale al collo.

## Da nascondere (più tardi)
Nel **turno 2** prendi dal sacchetto il foglio piegato **D6** e tienilo in tasca, chiuso. Lo nascondi **mentre si sparecchia il secondo**, prima del dolce, **in salotto**, dalla parte opposta rispetto alla stufa o al camino: dietro una cornice, sotto un libro, sotto un sottobicchiere su una mensola. Almeno due metri da qualsiasi fonte di calore. Te lo ricorderà il foglio dell'Atto 2.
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
<text x="170" y="246" font-size="8">piano di sopra: corridoio, camere, ripostiglio, secondo bagno</text>
</g></svg></div>
"""

PERCORSI = """
!g **La baita della storia.** Valgono questi percorsi, anche se la vostra casa è fatta diversamente.
- Nell'ingresso ci sono la porta di casa, la porta della cantina, la porta del bagno del piano terra e il quadro elettrico, dietro le giacche appese.
- Dall'ingresso si va in cucina e in salotto. Cucina e salotto comunicano anche direttamente, con una porta sempre aperta.
- La scala per il piano di sopra parte dal salotto. Sopra ci sono il corridoio, le camere, un ripostiglio e un secondo bagno.
- Per andare dalla cantina al salotto si passa per forza dall'ingresso. Per andare dalla cantina al piano di sopra, dall'ingresso e poi dal salotto.
"""

# ---------------------------------------------------------------------------
# PROLOGO
# ---------------------------------------------------------------------------
FATTI_0 = """
!g **Fatti accertati** (da tenere sott'occhio, non serve leggerli ad alta voce)
- 17:30. Ludo annuncia che a mezzanotte aprirà la capsula in diretta.
- 18:30 circa. Smette di nevicare.
- 18:44. Ultimo messaggio di Ludo: scende in cantina a registrare.
- Dalle 18:47 alle 19:03. Blackout in tutta la casa. Alle 19:03 Fede riattacca la corrente dal quadro elettrico nell'ingresso.
- 19:40. Dani trova Ludo morto in fondo alle scale della cantina.
- Dopo le 18:30 nessuno è entrato o uscito dalla casa.
"""

PROLOGO_SHARED = """
Sono le otto passate del 30 dicembre 2026. Alle cinque una valanga ha chiuso la strada al tornante del Crocifisso. Fino a domattina non sale e non scende nessuno.

Il 30 dicembre 2016 eravate in sette, tutti con diciassette anni, a passare il Capodanno qui, nella baita della nonna di Ludo: la Banda della Baita. Quella sera Ludo propose una capsula del tempo, una scatola di latta dei biscotti in cui ognuno mise una lettera con una cosa mai detta a nessuno. Propose anche il Fondo della Banda: cento euro a testa in Bitcoin, da dividere dopo dieci anni. Le dodici parole che servono per accedere al portafoglio finirono in una busta verde, dentro la scatola. Chi creò il portafoglio e chi scrisse le parole, ognuno lo ricorda a modo suo. La scatola finì in una nicchia in fondo alla cantina, nascosta da una cassetta di marmellate di nonna Pina: NON APRIRE FINO AL 30/12/2026.

Ludovico Zanardi, Ludo, oggi conduce Scheletri, il podcast più ascoltato del paese: gente comune che gli confessa i propri segreti, e lui che li racconta. A novembre vi ha scritto uno per uno: stessa baita, stessa data, si apre la capsula.

Siete arrivati nel pomeriggio. Ludo era qui da ieri e vi ha aperto la porta: «Di chiavi ne esistono due, la mia e quella di mia madre. Chi esce a fumare resta fuori.» Alle 17:30 Ludo vi ha chiamato in salotto, dove Sasha aveva acceso il palo santo, ha distribuito la cioccolata calda e ha detto:

> «Stanotte a mezzanotte apriamo la capsula, in diretta. Puntata speciale di Scheletri, trecentomila persone in ascolto. Tranquilli, le lettere non le ho lette. Quasi tutte.»

Ha riso solo lui. Poi ognuno è andato per conto suo. Verso le 18:30 ha smesso di nevicare. Alle 18:44 Ludo ha scritto sul gruppo:

<div class="phone">Ludo, 18:44<br>Scendo in cantina, devo registrare un pezzo per stanotte. Non cercatemi fino a cena, che mi rovinate l'audio 🎙️</div>

Alle 18:47 è saltata la corrente in tutta la casa, Wi-Fi compreso. Restavano la luce della stufa in salotto e le torce dei telefoni. Alle 19:03 la luce è tornata e dall'ingresso Fede ha gridato «Fatto!».

Nessuno ha cercato Ludo: stava registrando. Alle 19:40 Dani ha urlato dalla cantina. Ludo era ai piedi delle scale, a faccia in giù, con una ferita alla nuca. Accanto c'era il vecchio ferro da stiro in ghisa di nonna Pina, quello che si usa come fermaporta. Era morto.

Alle 19:50 avete chiamato il 112. Strada chiusa: i carabinieri salgono all'alba con il gatto delle nevi. Non toccate niente e non uscite. Alle 20:00 il vento ha fatto saltare l'antenna e da allora non c'è linea. Fede ha controllato con la torcia frontale da ogni porta e finestra: attorno alla casa la neve caduta fino alle 18:30 è intatta. Nessuno è entrato e nessuno è uscito. All'alba i carabinieri vorranno un verbale.
""" + MAPPA + PERCORSI + """
!w **Adesso**
1. Appendete il cartello SCENA DEL CRIMINE alla porta della cantina. Se la casa non ha una cantina, scegliete una porta chiusa: da ora è quella.
2. Ognuno legge in silenzio la propria parte privata del Prologo.
3. A turno ognuno legge ad alta voce il proprio «Chi sei» e dice dov'era quando è saltata la luce.
4. Un giro di domande in senso orario: **una domanda a testa, ognuno a una persona diversa**. Chi ne ha già ricevuta una non ne riceve altre finché il giro non è finito. Poi domande libere.
5. Prima del primo: verbale.

Ricordate: chi è innocente può tacere, ma se gli chiedono direttamente cosa ha visto o sentito deve rispondere il vero.
""" + FATTI_0

PRIV = {}
PRIV["prologo"] = {}

def missioni_segreto(cosa):
    return ("1. **Il tuo segreto (+1 e +1).** Qualcuno al tavolo ha la missione di scoprire " + cosa + ". "
            "Un punto se fino al voto non lo ammetti mai. Un punto se quella persona lo sbaglia, o ne scrive solo metà. "
            "*Verifica: alla Rivelazione si legge il retro della sua scheda.*")

def missioni_duello(nome):
    return ("2. **Il segreto di " + nome + " (+2).** Scoprilo e scrivilo sul retro della scheda di voto. Giusto a metà: +1. "
            "*Verifica: la Rivelazione.*")

PRIV["prologo"]["alex"] = """
!! **Sei innocente.** Non hai ucciso Ludo, ma hai diverse cose da nascondere.

## Tu e Ludo
Vi conoscete da sempre e da qualche anno vi punzecchiate. Ludo chiamava Baitly «l'app che prenota rifugi che non rispondono al telefono». A novembre ti ha detto: «Prima o poi faccio una puntata sulle startup finte. Indovina chi invito.»

## Il tuo segreto
Baitly non ha nessuna intelligenza artificiale. **BaitBot sei tu.** Di notte rispondi ai clienti dal telefono scrivendo «Sono BaitBot, come posso aiutarti?». Quando dormi ti sostituisce tuo cugino Ivano, che scrive tutto in maiuscolo. Il 7 gennaio gli investitori vogliono vedere l'IA dal vivo.

## Il Fondo della Banda
Baitly ha soldi per due mesi. Il Fondo potrebbe valere decine di migliaia di euro. Alle 16:00 hai chiesto a Ludo se stanotte lo avreste diviso. Ludo ha riso: «Il Fondo? Vedrai a mezzanotte.» Alle 18:31 gli hai scritto: «Dobbiamo parlare del fondo. ADESSO.» Nessuna risposta.

Alle 18:35, in salotto, hai detto a Sasha una frase che adesso suona male: «Se il Fondo vale quello che penso, stasera me lo prendo, con o senza Ludo.»

## Il blackout
- 18:40. Con Vale decidete di perquisire la camera di Ludo per trovare la capsula. Tu vuoi le dodici parole del Fondo. Vale dice di dover recuperare «una cosa» e non spiega cosa. Aspettate nel corridoio del piano di sopra.
- 18:43. Ludo esce dalla camera e scende con il telefono in mano. 18:45, entrate. Sul letto c'è lo zaino del podcast.
- La capsula non c'è. Sulla scrivania c'è una cartellina con delle lettere del 2016, già aperte, strette da una molletta. In cima c'è la tua. **La tiri via di fretta, senti uno strappo e te la infili in tasca**: «Roba mia.» Sotto ce n'è un'altra, «Gabri». Se ce ne siano ancora, non lo guardi. Sai che cosa c'è scritto nella tua: «Se il Fondo varrà qualcosa, me lo prendo tutto io.» Stasera non fa ridere.
- Nella cartellina c'è anche un foglio di Ludo, «SCALETTA DIRETTA, MEZZANOTTE». Lo fotografi, ma la foto è mossa. Si leggono solo le prime righe:
<div class="phone">1) ALEX: chi c'è davvero dietro il bot?<br>2) VALE: lo scontrino!!<br>3) DANI: porchetta-gate<br>(il resto è illeggibile)</div>
- **18:47. Salta la luce, e nello stesso momento ti scrive un cliente.** Dici a Vale «guardo di là» e ti chiudi nel ripostiglio in fondo al corridoio. Al buio non trovi i tasti, quindi detti la risposta a voce, da BaitBot. Poi un'altra, e un'altra ancora. Parlavi e guardavi lo schermo: di quello che succedeva fuori non hai sentito niente.
- 19:00 circa. Torni da Vale e dici: «Di là niente.» 19:03, torna la luce. 19:04, uscite di corsa e lasciate i cassetti aperti: prima Vale, che scende in salotto, poi tu, verso la tua camera.

**Il tuo alibi ha un buco di tredici minuti, quasi tutto il blackout.** Puoi dire che eri al piano di sopra con Vale, ma non «sempre»: sarebbe una bugia su Vale. E dire che cosa facevi nel ripostiglio vuol dire BaitBot.

## Cosa sai
- Ludo aveva tolto dalla capsula almeno la lettera di Gabri e la tua. La tua ce l'hai in tasca.
- Vale e Dani hanno qualcosa da nascondere (righe 2 e 3 della scaletta).

## Cosa puoi dire
Puoi mentire sul tuo segreto e su cosa facevi. Non puoi inventare fatti sugli altri.

## Missioni
""" + missioni_segreto("chi è davvero BaitBot") + "\n" + missioni_duello("Fede") + """
3. **Gli investitori (+1).** Nella tua busta c'è una lettera d'intenti di Baitly da ritagliare. Falla firmare da almeno due persone prima che si apra la busta dell'Atto 3. A chi firma conviene, se ti crede innocente: c'è scritto sul foglio. Di' a tutti la scadenza: dopo, le firme non valgono. *Verifica: mostri le due firme.*

!g **Una domanda per te**, a Dani: «Che cosa ci facevi in cantina, alle 19:40?»
"""

PRIV["prologo"]["vale"] = """
!! **Sei innocente.** Non hai ucciso Ludo. Ma se a mezzanotte la diretta fosse partita, la tua pasticceria avrebbe chiuso.

## Tu e Ludo
Ludo mangia i tuoi dolci dal liceo. A inizio dicembre è passato in pasticceria, ha assaggiato la Torta della Nonna e ha detto: «Buona. Sa di supermercato. Anzi, di discount.»

## Il tuo segreto
La Torta della Nonna premiata come miglior torta della Lombardia **è la torta surgelata del discount MegaSconto, 4,99 euro.** La scongeli, la scaldi, ci metti lo zucchero a velo e la vendi a 32 euro. Il resto della pasticceria lo fai davvero tu. Ludo ha trovato uno scontrino, non sai come, e voleva parlarne in diretta.

## La tua lettera del 2016
Nella capsula c'è la tua lettera. In gita a Barcellona il portafoglio del professor Vianello l'avevi trovato tu, ci avevi comprato quattordici churros e poi l'avevi rimesso nella sua giacca.

## Il pomeriggio
- 16:30. Mentre portavi in casa la spesa, dietro la legnaia hai sentito Ludo e Fede litigare. Ludo: **«O paghi, o lo dico a mia madre. E a mezzanotte lo dico in diretta.»** Fede: **«Prova a farlo e vedi.»** Non sai di cosa parlassero.
- Dalle 17:30 alle 18:30 eri in salotto con la cioccolata. Hai ancora il palo santo di Sasha sul maglione.

## Il blackout
- 18:40. Con Alex decidete di perquisire la camera di Ludo. Alex cerca la capsula e le dodici parole del Fondo. Tu cerchi lo scontrino, o qualunque cosa Ludo abbia su di te.
- 18:43. Ludo esce dalla camera e scende con il telefono in mano. 18:45, entrate. Sul letto c'è lo zaino del podcast.
- Niente capsula, niente scontrino. Sulla scrivania c'è una cartellina con delle lettere del 2016, strette da una molletta. **Alex ne tira via una e se la infila in tasca**, di fretta: «Roba mia.» Di chi fosse non l'hai letto. Sotto vedi il nome «Gabri». Quante altre ce ne siano, non lo sai.
- Nella cartellina c'è anche un foglio di Ludo, «SCALETTA DIRETTA, MEZZANOTTE». Leggi solo le prime righe: «1) ALEX… 2) VALE: lo scontrino!! 3) DANI: porchetta-gate».
- **18:47. Salta la luce. Alex dice «guardo di là» ed esce.** Dove vada non lo vedi. Tu resti a rovistare nei cassetti con la torcia del telefono, brontolando. Verso le 18:55 senti qualcuno correre in corridoio: non sai chi.
- **19:00 circa. Alex torna**, di fretta, con il telefono in mano. Dice: «Di là niente.»
- 19:03, torna la luce. 19:04, uscite di corsa e lasciate i cassetti aperti. Tu scendi la scala che porta in salotto.
- **19:05. In salotto Sasha è sul tappeto davanti alla stufa**, gambe incrociate, occhi chiusi. Chiedi «Tutto bene?». Risposta: «Namasté», senza aprire gli occhi.

**Dalle 18:47 alle 19:00 non eravate insieme.** Per dire dov'eri devi ammettere la perquisizione. E se ti chiedono se Alex è rimasto sempre con te, di' il vero.

## Cosa puoi dire
Puoi mentire sul tuo segreto e su cosa facevi. Non puoi inventare fatti sugli altri.

## Missioni
""" + missioni_segreto("che cosa vendi davvero") + "\n" + missioni_duello("Dani") + """
3. **L'ordinazione (+1).** Prima del voto fai promettere ad almeno due persone, ad alta voce, che compreranno la tua Torta della Nonna. Va bene anche «te la compro se…». *Verifica: quelle due persone lo confermano.*

!w **DEVI dire** durante l'aperitivo, quando si parla del blackout: «Alle 19:05 ho visto Sasha in salotto che meditava.» È vero. Non hai l'obbligo di dire da dove arrivavi.

!g **Una domanda per te**, a Sasha: «Durante il buio hai sentito passare qualcuno?»
"""

PRIV["prologo"]["gabri"] = """
!! **Sei innocente.** Non hai ucciso Ludo. Però hai rubato una canzone e hai fatto saltare la luce.

## Tu e Ludo
Il 30 dicembre 2016, davanti alla stufa, Ludo suonò alla chitarra una canzone sua, «Neve a dicembre». Tu la ricopiasti sul diario parola per parola. Nel 2025 l'hai incisa cambiando due accordi: trenta milioni di ascolti, Sanremo Giovani, un contratto con una casa discografica. Ludo non ha mai detto niente, fino a oggi.

Alle 17:40 Ludo ti ha preso il braccio e ha detto piano: «A mezzanotte leggo la tua lettera del 2016, quella sulla canzone. Senza rancore.» Alle 17:58 gli hai scritto: «ti prego, non stasera. ne parliamo?» Nessuna risposta.

## Il segreto principale
La canzone non è tua.

## Il segreto minore
**Il blackout l'hai causato tu.** Alle 18:47, in camera, per girare un video, hai attaccato alla stessa ciabatta phon, piastra, un caricatore, l'alimentatore della ring light e la stufetta elettrica. È saltato tutto, con puzza di plastica bruciata.

## Il 2016
Il portafoglio del Fondo non l'hai creato tu: non sapevi nemmeno cosa fosse un Bitcoin. Ricordi Ludo che dettava le parole, ridendo. Chi scriveva non lo ricordi.

## Il blackout
- 18:50. Stacchi dal cavo la ring light, che ha una piccola batteria, e la usi come lampada. Scendi la scala, che arriva in salotto. Dall'ingresso senti Fede che impreca contro il quadro elettrico: alla luce ci pensa già Fede, tu vai in cucina a cercare una torcia.
- 18:52 circa. Attraversi il salotto con la luce puntata per terra per non inciampare. **Non guardi verso la stufa: se c'era qualcuno, non lo sai.**
- 18:53. In cucina, al buio, urti qualcuno che sa di affumicato. Dici «scusa». Ti risponde «scusa» una voce con la bocca piena: è Dani. Niente torcia.
- 18:54. Torni indietro di corsa dal salotto, sali la scala, fai tutto il corridoio e ti chiudi in camera. Non hai visto né sentito nessuno: avevi solo paura. Verso le 19:01 trovi la spina della ciabatta, dietro il letto, e la stacchi dal muro. Alle 19:03 torna la luce.
- 19:10. Nascondi la ciabatta nell'ingresso, con quello che c'è attaccato. La stufetta no, è troppo grande. Nella casa vera stasera l'ha nascosta un'altra persona, ma nella storia sei tu.

**Il telefono era agganciato alla ring light e ha registrato tutto il tempo.** Il video non l'hai riguardato: comincia con te che attacchi la stufetta. Ora il telefono è scarico, in carica in camera.

## Cosa puoi dire
Puoi mentire sulla canzone, sul blackout, su cosa facevi in camera e sul video. Su chi hai sentito o urtato, se te lo chiedono, di' il vero.

## Missioni
""" + missioni_segreto("la verità sulla canzone") + "\n" + missioni_duello("Alex") + """
3. **Il tormentone (+1).** Prima del voto fai cantare ad alta voce ad almeno una persona un pezzo del ritornello: «Neve a dicembre, cadi piano, che domani non c'è». *Verifica: l'avete sentito tutti.*

!g **Una domanda per te**, a Vale: «Da dove arrivavi, quando è tornata la luce?»
"""

PRIV["prologo"]["dani"] = """
!! **Sei innocente.** Non hai ucciso Ludo. Però il corpo l'hai trovato tu, e di solito si sospetta prima di chi trova il corpo.

## Tu e Ludo
Al liceo Ludo ti portava a tutte le sagre. A ottobre ti ha mandato una foto: tu, a una sagra, con un panino alla porchetta grande come un avambraccio. Sotto aveva scritto «il corpo è un tempio». Da allora ogni tanto ti scrive «porchetta-gate». Se quella foto esce, il contratto con VegaVita, lo sponsor che ti paga 2.000 euro al mese, salta.

## Il tuo segreto
**Non sei vegan.** Ci hai provato per tre settimane nel 2021. Da allora fingi. In valigia hai portato mezzo chilo di speck e l'hai messo in frigo con la sua vaschetta, avvolta nella stagnola, e sopra hai scritto «TOFU AFFUMICATO». Anche il latte d'avena ti fa schifo, ma tutti pensano che sia la tua bevanda preferita.

## Il pomeriggio
Alle 17:40, in corridoio, hai visto Ludo prendere Gabri per un braccio e dire qualcosa all'orecchio. Gabri ha cambiato faccia.

## Il blackout
- 18:45. In cucina non c'è nessuno e apri il pacchetto del «tofu affumicato».
- 18:47. Salta la luce. Continui a mangiare al buio.
- 18:50. Dall'ingresso senti **Fede che impreca contro il quadro elettrico**. Dura poco: **verso le 18:51 smette di colpo. Fino alle 18:57 circa dall'ingresso non arriva più una parola.** Poi ricomincia a imprecare.
- 18:53 circa. Qualcuno arriva dal salotto con una luce ad anello puntata sul pavimento e ti viene addosso. Il cerchio è rigido, la persona dice «scusa» e sa di vaniglia. Rispondi «scusa» con la bocca piena e non capisci chi sia. Se ne va subito da dove è venuta.
- 19:03. Torna la luce. Fino a quel momento non lasci mai la cucina.
- 19:40. Con la vaschetta vuota dello speck in tasca apri la porta della cantina, che è chiusa, e scendi per buttarla nei bidoni dove nessuno guarda. In fondo alle scale c'è Ludo. Urli e corri su a chiamare gli altri. Mentre scendono, infili la vaschetta sotto un cuscino del salotto, poi torni giù.
- Controlli Ludo: è morto. Il referto lo racconterai nell'Atto 1.

## Cosa puoi dire
Puoi mentire su cosa facevi in cucina («bevevo un bicchiere d'acqua») e sul perché alle 19:40 eri in cantina («le patate»). Non puoi mentire su ciò che hai visto o sentito degli altri.

## Missioni
""" + missioni_segreto("che cosa mangi davvero") + "\n" + missioni_duello("Gabri").replace("Il segreto di Gabri", "Il segreto di Gabri sulla canzone") + """
3. **Il biglietto (+1).** Se in cucina salta fuori un biglietto sul latte d'avena, tutti penseranno che sia tuo. Non lo è. Scrivi sul retro della scheda di voto chi l'ha scritto. *Verifica: la Rivelazione.*

!g **Una domanda per te**, a Gabri: «Che cosa ti ha detto Ludo in corridoio, alle 17:40?»
"""

PRIV["prologo"]["fede"] = """
!! **Sei innocente.** Non hai ucciso Ludo, ma oggi pomeriggio gli hai detto una frase che ora suona molto male.

## Tu e Ludo
Nel 2016 Ludo ti diede una copia delle chiavi della baita, «per le emergenze, visto che sei l'unica persona del gruppo che vive quassù». Se n'è dimenticato per dieci anni. Tu no.

## Il tuo segreto
**Da tre inverni, da gennaio a marzo, dormi in questa baita di nascosto.** In valle un monolocale costa 1.400 euro al mese, sono quasi tutti affitti brevi, e con lo stipendio da insegnante di sci non ci arrivi. La famiglia di Ludo d'inverno non sale mai. Hai anche la chiave della cassetta della posta. A tradirti è stata la bolletta della luce di febbraio: trecento euro in una casa vuota. Ieri Ludo ha trovato il tuo sacco a pelo nell'armadio della cantina, si è ripreso le chiavi e se le è messe nella giacca.

## Le 16:30
Dietro la legnaia Ludo ti ha detto: «Tre inverni gratis. O paghi, o lo dico a mia madre. E a mezzanotte lo dico in diretta.» Voleva seimila euro. Hai risposto a denti stretti: **«Prova a farlo e vedi.»** Con Ludo non avevi nessun altro appuntamento.

Mezz'ora prima, alle 16:00, portavi in casa la legna e hai sentito Alex chiedere a Ludo: «Il Fondo stanotte lo dividiamo, vero?» Ludo ha riso: «Il Fondo? Vedrai a mezzanotte.»

## Il blackout
- 18:47. Sei nel bagno del piano terra, che dà sull'ingresso, con l'acqua aperta. Buio.
- 18:50. Esci nell'ingresso. Sai dov'è il quadro elettrico, dietro le giacche appese. Rialzi l'interruttore e scatta di nuovo, due o tre volte. Imprechi a voce alta.
- **18:51. Tra le giacche c'è quella di Ludo. Smetti di imprecare e le frughi nelle tasche: rivuoi le tue chiavi.** Non ci sono: ne avrà messa un'altra. Passi alle giacche degli altri, borbottando sottovoce.
- Poco dopo le 18:51 senti **due tonfi sordi**, vicini. Pensi a qualcuno che inciampa al buio.
- 18:55. Il telefono muore e la torcia si spegne. Alle 18:57 torni al quadro, a tentoni, e ricominci a imprecare.
- **18:58. Cigola la porta della cantina. Qualcuno ti passa accanto**, a un metro, veloce, col fiato corto, e qualcosa gli sbatacchia in mano, come un coperchio. Dici: «Ludo? Sei tu? Fammi luce.» Nessuna risposta. Nel buio non capisci se va in cucina o in salotto.
- 19:03. L'interruttore finalmente tiene. «Fatto!» Poi vai in cucina ad aiutare, fino alle 19:40.

## Cosa puoi dire
Puoi mentire su quanto conosci la casa e su cosa cercavi nelle giacche («un secondo interruttore»). Sui tonfi e sulla persona delle 18:58 puoi tacere, ma se te lo chiedono direttamente di' il vero.

## Missioni
""" + missioni_segreto("che legame hai con questa baita") + "\n" + missioni_duello("Vale") + """
3. **Le chiavi (+1).** Se salta fuori un mazzo di chiavi con un portachiavi rosso, alla Rivelazione deve essere nella tua tasca. Quando è sul tavolo puoi prenderlo solo senza farti vedere (regola «Prendere un reperto dal tavolo»). *Verifica: lo tiri fuori dalla tasca e nessuno ti ha fermato.*

!g **Una domanda per te**, ad Alex: «Tra una settimana incontri il fondo di Milano e stasera cerchi ancora chi investe. Come sta Baitly, a soldi?»
"""

PRIV["prologo"]["sasha"] = """
<div class="box warn" style="font-size:1.25em;text-align:center"><b>Hai ucciso tu Ludo.</b></div>

Nessuno lo sa. Hai tutta la cena per farla franca. Se ti senti sotto tiro, rispondi con una domanda, oppure «l'ho già detto», e versati da bere.

## Il Fondo
**Il portafoglio Bitcoin del Fondo l'hai creato tu**, nel 2016, e le dodici parole le hai scritte tu su un cartoncino, con la tua penna verde e dei piccoli soli accanto ai numeri. Prima di chiudere la busta le hai fotografate di nascosto. Nella lettera per la capsula l'hai confessato. Avevi diciassette anni.

Nel novembre 2021 avevi un burnout e molti debiti. **Hai svuotato il portafoglio**: 0,82 Bitcoin, circa 45.000 euro. Hai pagato i debiti e hai aperto lo studio Respira. A chi chiede, dici che è stato un prestito di famiglia.

## Cosa aveva scoperto Ludo
Nel 2016 Ludo si era salvato l'indirizzo del portafoglio. A dicembre, per preparare la puntata, ha controllato il saldo: zero. Stamattina ha aperto la capsula per capire chi fosse stato, ha letto la tua lettera e alle 18:15 ti ha detto all'orecchio: «Alle 18:45 in cantina. Restituisci tutto, al valore di oggi. Altrimenti a mezzanotte lo sanno trecentomila persone.»

## Cosa è successo davvero (non dirlo mai)
- 17:50. In cucina attacchi al frigo un biglietto: «Il latte d'avena nel frigo è MIO». Penna verde, niente firma.
- 18:46. Dal salotto passi nell'ingresso (Fede è in bagno, con l'acqua aperta). Dal fondo della cantina Ludo ti dice di chiudere la porta. «E quel ferro portalo giù, che ci si inciampa.» Togli il ferro da stiro che tiene aperta la porta, scendi e lo posi per terra, accanto a te.
- Ludo ha la capsula aperta su uno scaffale e la tua lettera in mano. Ride: «Anche Gabri passerà una brutta mezzanotte.»
- 18:47. Blackout. Discutete a bassa voce, alla luce del suo telefono.
- 18:51 circa. Ludo si volta verso lo scaffale. Il ferro è lì, accanto ai tuoi piedi. Lo colpisci due volte.
- Dalle 18:52 alle 18:57. Il telefono gli è finito sotto, quindi fai tutto a tentoni. Lo sistemi ai piedi delle scale, come se fosse caduto. Strofini il ferro con uno straccio. Gli strappi di mano la tua lettera. Nella scatola c'è anche la busta verde, scritta da te: al buio non la trovi, quindi prendi tutta la scatola. Il coperchio ti cade e fa rumore.
- 18:58. Risali. La porta cigola. Nell'ingresso, al buio, la voce di Fede dice: «Ludo? Sei tu? Fammi luce.» Non rispondi e vai in salotto.
- 18:59. In salotto, alla luce della stufa, trovi la busta verde. **Nel fuoco finiscono la tua lettera, la busta verde e lo straccio.** La scatola la infili nel sottoscala, dietro le coperte. (Nella casa vera l'ha nascosta un'altra persona: non sai dove.)
- 19:03. Torna la luce. Ti siedi sul tappeto, gambe incrociate, occhi chiusi. Le cuffiette sono ancora sul cuscino, dove le avevi lasciate.
- 19:05. Scende Vale: «Tutto bene?» Rispondi «Namasté».

## La tua versione
> «Dalle 18:40 alle 19:10 ero in salotto a meditare davanti alla stufa, con le cuffiette. Occhi chiusi. Non ho visto nessuno.»

Vale ti ha visto alle 19:05: usalo. Se qualcuno racconta di essere passato dal salotto al buio, confermalo: «Sì, dei passi li ho sentiti, la musica era bassa. Non ho aperto gli occhi.» Diventa il tuo alibi.

Se più avanti la versione cede, ne hai una seconda: **eri in salotto, ma sul divano in fondo, al buio**, perché davanti alla stufa faceva troppo caldo.

## Cosa puoi fare
Puoi mentire su tutto, tranne su nascondigli, regole e punti. I suggerimenti di questi fogli sono consigli.

## Su chi spostare i sospetti
- **Fede**: alle 16:30 hai visto dalla finestra Ludo e Fede litigare dietro la legnaia. Durante il blackout era all'ingresso, a un metro dalla porta della cantina.
- **Gabri**, se si scopre chi ha fatto saltare la luce: proprio mentre Ludo era in cantina.
- **Alex**: alle 18:35 ti ha detto «Se il Fondo vale quello che penso, stasera me lo prendo, con o senza Ludo». È vero, puoi ripeterlo. Tienilo per quando serve.

Se ti chiedono chi creò il portafoglio o chi scrisse le parole: «Non me lo ricordo. Forse Alex, era roba da startup.» La busta verde non c'è più: nessuno può confrontare la scrittura.

!g **Una domanda per te**, a Fede: «Che cosa vi siete detti tu e Ludo, dietro la legnaia?»

## Missioni
1. **Farla franca (+3).** Non essere la persona più votata. Se sei a pari merito al primo posto: +1. *Verifica: lo spoglio.*
2. **Voti sbagliati (+1 per voto).** Un punto per ogni altra persona che non vota te, e un punto in più se vota proprio il nome che hai scritto tu. Il tuo voto non conta, e sulla tua scheda non scrivi mai il tuo nome. *Verifica: lo spoglio.*
3. **Fumo negli occhi (+1 per indicazione).** Un punto ogni volta che nel verbale (Prologo, Atto 1, Atto 2) un'altra persona indica qualcuno che non sei tu. *Verifica: il verbale.*
4. **Il finale (+2).** Confessa davanti a tutti, con parole tue: che cosa hai fatto e perché. Puoi farlo da quando tutte le schede sono nella ciotola, e prima che qualcuno apra la busta finale. *Verifica: il tavolo.*
"""


# ---------------------------------------------------------------------------
# ATTO 1
# ---------------------------------------------------------------------------
ATTO1_SHARED = """
Mentre servite il primo, Dani riferisce quello che ha visto chinandosi su Ludo alle 19:41.

## Il referto di Dani
- Due colpi alla nuca, dati da dietro. Ludo non è caduto dalle scale: le prime macchie sono vicino allo scaffale, in fondo alla cantina. Qualcuno l'ha spostato perché sembrasse un incidente.
- La ferita ha la forma della punta del ferro da stiro. Di sangue ce n'è poco: chi ha colpito può non avere niente addosso. Il ferro è stato strofinato con uno straccio, che non si trova.
- Nessun segno di lotta. Ludo dava le spalle a chi l'ha colpito.
- Lo smartwatch di Ludo ha registrato l'ultimo battito alle 18:53, pochi minuti dopo i colpi: è successo durante il blackout.

## La cantina
- Il ferro da stiro di solito sta in cima alle scale e tiene aperta la porta, che altrimenti si chiude da sola. Quando Ludo registrava la voleva chiusa, per il rumore, e il ferro finiva giù. Che fosse in cantina non vuol dire che qualcuno avesse un piano.
- In fondo alla cantina la nicchia è aperta e vuota. Sullo scaffale davanti è rimasto un rettangolo senza polvere: per dieci anni c'è stata appoggiata la cassetta di marmellate che la nascondeva. La capsula del tempo non c'è più.
- Il telefono di Ludo era sotto il corpo. È bloccato, ma sullo schermo si leggono le ultime notifiche:

<div class="phone">Gabri, 17:58: ti prego, non stasera. ne parliamo?<br>Mamma, 18:10: Ludo hai acceso la stufa?? Copriti<br>Alex, 18:31: Dobbiamo parlare del fondo. ADESSO.<br>Promemoria: Cantina, ultima possibilità</div>

Ludo aveva un appuntamento. Non è scritto con chi, e nemmeno a che ora.

## Prima del secondo
- **Perquisizione.** Zone: cucina e ingresso. Ci sono **3 cose** da trovare. Sette minuti. Chi trova dice «trovato».
- **Verbale.** Al tre ognuno indica chi sospetta di più; si scrive l'indicazione di ciascuno.

!g **Fatti accertati** (da tenere sott'occhio, non serve leggerli ad alta voce)
- Ludo è stato colpito in cantina tra le 18:48 e le 18:53, durante il blackout (18:47-19:03), da dietro, con il ferro da stiro.
- Ludo aveva un appuntamento in cantina («ultima possibilità»), dopo le 18:44. L'ora precisa non si sa.
- La capsula del tempo è sparita dalla cantina.

Ora ognuno legge la propria parte privata dell'Atto 1.
"""

PRIV["atto1"] = {}
PRIV["atto1"]["alex"] = """
## Il tuo messaggio
Il messaggio delle 18:31 adesso l'hanno visto tutti. Una risposta vera: volevi sapere se stanotte lo avreste diviso. Che Baitly ha soldi solo per due mesi non è il tuo segreto: se te lo chiedono, o lo dici o rispondi «non te lo dico».

## Ivano
Alle 19:58, due minuti prima che cadesse l'antenna, ti è arrivato un messaggio di tuo cugino:

<div class="phone">Ivano, 19:58<br>UN CLIENTE CHIEDE SE IL RIFUGIO HA LA SPA. HO RISPOSTO DI SI. CE L'HA?</div>

Non puoi più rispondergli. Se qualcuno nota che sei in pensiero, inventa.

## Se ti accusano
Adesso Vale deve dire che dalle 18:47 alle 19:00 non eravate insieme. Non puoi negarlo. Eri al piano di sopra, nel ripostiglio: questo è vero e puoi dirlo. Che cosa facevi lì dentro è il tuo segreto, e puoi inventarlo.
"""
PRIV["atto1"]["vale"] = """
## Lo scontrino
In cucina potrebbe saltare fuori uno scontrino che ti riguarda. Una scusa possibile: le torte del discount sono per la merenda dei dipendenti.

## La lite delle 16:30
!w **DEVI raccontare a tutti**, entro la fine del primo, che cosa si sono detti Ludo e Fede dietro la legnaia: «O paghi, o lo dico a mia madre. E a mezzanotte lo dico in diretta.» «Prova a farlo e vedi.»

## Alex
!w **DEVI raccontare a tutti**, entro la fine del primo, se non l'hai già fatto: dalle 18:47, appena è saltata la luce, tu e Alex non eravate più insieme. Vi siete rivisti solo verso le 19:00, e Alex aveva fretta. Dove fosse, non lo sai. Che cosa facevate prima puoi tenertelo: basta «eravamo di sopra».

!g **Una domanda per te**, a Gabri: «"Non stasera" che cosa?»
"""
PRIV["atto1"]["gabri"] = """
## La ciabatta bruciata
Se nell'ingresso salta fuori una ciabatta elettrica bruciata con attaccato l'alimentatore di una ring light, penseranno a te, e avranno ragione: il blackout l'hai causato tu, per sbaglio. Puoi negare, oppure ammettere il blackout e tenerti il segreto della canzone.

## Il tuo messaggio
Il messaggio delle 17:58 («ti prego, non stasera») l'hanno visto tutti. Se ti chiedono a cosa si riferiva, puoi inventare.

!g **Una domanda per te**, ad Alex: «Con chi parlo, se scrivo a BaitBot alle tre di notte?»
"""
PRIV["atto1"]["dani"] = """
## Un dettaglio del referto
Una cosa non l'hai detta ad alta voce: **la mano destra di Ludo era chiusa a pugno**, come se stringesse qualcosa che poi gli è stato tolto. Non hai provato ad aprirla. Puoi dirlo quando vuoi.

!w **DEVI raccontare a tutti** entro la fine del primo, se non l'hai già fatto: «Alle 18:50 Fede imprecava all'ingresso. Alle 18:51 ha smesso di colpo e fino alle 18:57 non ho sentito più una parola.» Puoi dire che in cucina stavi bevendo.

## Il biglietto del frigo
Se in cucina salta fuori un biglietto sul latte d'avena, guarderanno te. Non è tuo: tu scrivi in stampatello, a matita. Dire che il latte d'avena ti fa schifo, però, per chi si dichiara vegan sarebbe strano.
"""
PRIV["atto1"]["fede"] = """
## È ora di parlare
Finora potevi tacere. Adesso si sa che Ludo è stato ucciso durante il blackout, e tu eri lì accanto.

!w **DEVI raccontare a tutti**, entro la fine del primo, se non l'hai già fatto:
- i due tonfi, poco dopo le 18:51;
- la persona delle 18:58: la porta della cantina che cigola, il fiato corto, qualcosa che sbatacchia, nessuna risposta. Non sai se sia andata in cucina o in salotto. Dal salotto, poi, si sale al piano di sopra.

## Ti chiederanno del silenzio
Dalla cucina si sentiva che imprecavi e che poi hai smesso, per sei minuti. Cercavi le tue chiavi nelle giacche. Puoi dire che cercavi un secondo interruttore. È una scusa debole e se ne accorgeranno.

Una cosa che hai visto e puoi dire: l'interruttore scattava appena lo rialzavi, e alle 19:03 invece ha tenuto. Da qualche parte era attaccato qualcosa che poi qualcuno ha staccato.
"""
PRIV["atto1"]["sasha"] = """
## Situazione
Sanno che è un omicidio. Il promemoria «Cantina, ultima possibilità» non riporta il tuo nome. Puoi suggerire una lettura: «Ultima possibilità sembra un ricatto. Chi doveva dei soldi a Ludo?»

## Fede
Fede dirà che alle 18:58 qualcuno è salito dalla cantina, e che non sa dove sia andato. Risposta pronta: «Comodo. L'unica persona che l'ha sentito era a un metro dalla porta.» Poi lascia parlare gli altri.

## Alex
Vale dirà che dalle 18:47 alle 19:00 non erano insieme. Aggiungi solo: «Verso le sette la scala l'ho sentita scricchiolare.» Non è vero, ma nessuno può smentirti.

## Se saltano fuori
- **La ciabatta bruciata**: indica Gabri.
- **Il biglietto del latte d'avena**: è tuo. Se dicono che è di Dani, non correggere. Se te lo chiedono puoi negare: nessuno può ancora confrontare la scrittura.
- **La puzza di bruciato**: «La ciabatta. O il mio palo santo.»
- **La mano chiusa di Ludo**: «Cadendo si stringono i pugni. O no, Dani?»
"""

# ---------------------------------------------------------------------------
# ATTO 2
# ---------------------------------------------------------------------------
ATTO2_SHARED = """
Arriva il secondo. Sono quasi le dieci.

## Novità
Siete saliti insieme nella camera di Ludo. I cassetti della scrivania sono aperti: qualcuno ha già frugato qui. Nella tasca dello zaino del podcast, dove nessuno aveva guardato, c'è un foglietto scritto da Ludo:

<div class="phone">OGGI<br>✓ capsula<br>✓ Gabri, 17:40<br>Fede: 6.000 €, entro stasera<br>Alex: il fondo. Dirglielo a voce</div>

## Prima del dolce
- **Perquisizione.** Zone: salotto e zona notte (solo spazi comuni, niente valigie). Ci sono **3 cose** da trovare. Sette minuti.
- **Verbale.**
- Mentre si sparecchia, chi ha in tasca i fogli D5 e D6 li nasconde.

Ora ognuno legge la propria parte privata dell'Atto 2.
"""

PRIV["atto2"] = {}
PRIV["atto2"]["alex"] = """
## La foto mossa
Hai schiarito la foto della scaletta di Ludo, e si legge una riga in più. Puoi dirla a tutti o tenertela.

<div class="phone">4) FEDE: bolletta di febbraio?!</div>

## La tua lettera
Nella capsula non c'è: ce l'hai in tasca, e adesso Vale deve dirlo a tutti. Ammetti che è la tua lettera. Che cosa c'è scritto, per ora, non dirlo: «Scemenze da diciassettenne». Il testo lo trovi nell'Atto 3.
"""
PRIV["atto2"]["vale"] = """
## I cassetti
Li avete lasciati aperti tu e Alex. È ora di dirlo. Sullo scontrino puoi continuare a tacere.

!w **DEVI raccontare a tutti**, entro la fine del secondo, se non l'hai già fatto: tu e Alex avete frugato in camera di Ludo dalle 18:45. Nella cartellina sulla scrivania c'erano delle lettere della capsula. Alex ne ha tirata via una e se l'è messa in tasca: «Roba mia.» Subito dopo è saltata la luce.

!w **Da nascondere.** Hai in tasca il foglio **D5**. Mentre si sparecchia, prima del dolce, nascondilo **in zona notte**, chiuso, in un posto facile.
"""
PRIV["atto2"]["gabri"] = """
## La corsa
Vale ha sentito qualcuno correre nel corridoio di sopra, alle 18:55. Eri tu. Puoi dirlo: spiega da dove arrivavi.

## La tua lettera
Se trovano la capsula, la tua lettera non ci sarà. Ludo l'aveva tolta: te l'ha detto lui alle 17:40.

!g **Una domanda per te**, ad Alex: «Che cosa doveva dirti Ludo a voce?»
"""
PRIV["atto2"]["dani"] = """
## Lo scontro al buio
Se non l'hai ancora raccontato, pensaci: alle 18:53 qualcuno ti è venuto addosso in cucina. È l'unica persona che può dire dov'eri.

## Le 18:58
Dopo quello scontro in cucina non è entrato più nessuno. Puoi dare la tua parola.

## La vaschetta
Se in salotto salta fuori una vaschetta di speck vuota, è tua. Puoi provare a dire che era di Ludo.

## Se trovano la capsula
Dentro c'è la tua lettera del 2016, scritta a matita in stampatello: il vaso di nonna Pina e il gatto Brontolo. Puoi leggerla tu.
"""
PRIV["atto2"]["fede"] = """
## I seimila euro
Adesso tutti sanno che Ludo voleva soldi da te. È vero, ma **l'appuntamento in cantina non era con te**: questo puoi giurarlo. Sul motivo dei soldi puoi mentire, è il tuo segreto.

## Se trovano il mazzo di chiavi
Quello con il portachiavi rosso è tuo. Ludo te l'aveva dato nel 2016 per le emergenze, ed è vero. Sulla chiave della cassetta della posta puoi inventare.

!w **Da nascondere.** Hai in tasca il foglio **D6**. Mentre si sparecchia, prima del dolce, nascondilo, chiuso, **in salotto**, lontano dalla stufa vera.
"""
PRIV["atto2"]["sasha"] = """
## Il foglietto di Ludo
È il tuo momento migliore: «Seimila euro entro stasera, ultima possibilità in cantina. Mi sembra chiaro.» Non insistere: lo diranno gli altri.

## La capsula
Dentro ci sono le lettere di Dani, Vale, Fede e Ludo. **Ne mancano tre: la tua, quella di Gabri e quella di Alex.** La tua l'hai bruciata. Quella di Gabri l'aveva tolta Ludo. Di quella di Alex non sai niente. Manca anche la busta verde, bruciata da te.

- Aspetta che Gabri dica che la sua l'aveva presa Ludo. Poi: «Allora avrà tolto anche la mia.» È un'ipotesi, non devi spiegare come lo sai.
- «La busta con le parole non c'è. Chi l'ha presa vuole il Fondo. Chi ne parlava, oggi?» Nessuno sa ancora che il Fondo è vuoto.

## Se saltano fuori
- **La lettera in tasca ad Alex**: «Tredici minuti senza testimoni, e torna verso le sette. Fede che cosa ha sentito, due minuti prima?» E racconta la frase delle 18:35.
- **La corsa delle 18:55**: Vale l'ha sentita, Alex no. Fallo notare.
- **Il mazzo di chiavi**: è di Fede. «Ecco perché al buio si muove così bene.»
"""

# ---------------------------------------------------------------------------
# ATTO 3
# ---------------------------------------------------------------------------
ATTO3_SHARED = """
Arriva il dolce. Manca poco alla diretta che non ci sarà.

## Il telefono di Ludo
Il telefono è sul tavolo, bloccato da un PIN di sei cifre. Ludo usava sempre una data, nel formato giorno, mese, anno a due cifre. In un'intervista aveva detto che il suo PIN era «la notte in cui ho scritto la mia prima canzone».

Chi pensa di avere il PIN lo prova. Dopo tre errori la stessa persona aspetta due minuti. Chi lo sblocca legge a tutti quello che trova.

<div data-w="pin" data-label="Il telefono di Ludo: inserisci il PIN"></div>

## Poi
- **Parti private.** Ognuno legge la propria **solo dopo che il telefono è stato letto a tutti**.
- **Racconti.** Chi ha un «DEVI» lo dice, e ne discutete. Una persona ha scritto «per ultimo»: quando gli altri hanno finito, ascoltatela.
- **Perquisizione breve.** Solo dopo i racconti. Zone: zona notte e salotto. Ci sono **2 fogli** da trovare. Quattro minuti. Leggete i fogli a tutti.
- **Arringhe.** Fino a un minuto a testa, seduti al tavolo. Chi accusi e perché, senza ripetere le prove già dette da altri.
- **Voto.** Schede compilate, piegate, nella ciotola. Poi si apre la busta finale.

<div class="small" style="transform:rotate(180deg);text-align:center;margin-top:8mm">Aiuto per il PIN, dopo cinque minuti: la data è in una delle lettere della capsula.</div>
"""

PHONE = """
<div class="phone"><b>Portafoglio: «Fondo Banda»</b><br>Saldo: 0,00000000 BTC<br>Ultimo movimento: 14/11/2021, 18:26<br>Inviati 0,82 BTC (circa 45.000 euro in quel momento) a un indirizzo sconosciuto</div>

<div class="phone"><b>Nota vocale: «Diretta mezzanotte, finale»</b><br>30/12/2026, 18:20, trascrizione automatica</div>

> «Allora, il finale. Il Fondo della Banda è vuoto. Da cinque anni. Una persona dei sei se l'è preso, e stasera è qui che beve la mia cioccolata. Stamattina ho aperto la capsula e ho trovato la confessione, scritta a diciassette anni, prima ancora di farlo. Prima di cena ultima possibilità: o rende tutto, o a mezzanotte faccio il nome.»

<div class="phone"><b>Galleria: ultima foto</b><br>30/12/2026, 09:14</div>

La capsula, senza coperchio, su uno scaffale della cantina. Ci sono **sette buste bianche**, con i nomi scritti da nonna Pina: Alex, Dani, Fede, Gabri, Ludo, Sasha e Vale. E c'è **una busta verde**.
"""

PRIV["atto3"] = {}
PRIV["atto3"]["alex"] = """
## La tua lettera
!w **DEVI leggerla a tutti** prima della perquisizione. È scritta in verde, e manca l'angolo in alto: di' anche questo.

> «…2016. La cosa che non ho mai detto a nessuno: il mio record a Flappy Bird non è 312. È 9. NOVE. E fra dieci anni voglio i milioni senza fare niente. Se il Fondo varrà qualcosa, me lo prendo tutto io, ahah.»

Suonerà come la confessione di cui parla Ludo. Tu però il Fondo non l'hai toccato: oggi volevi ancora dividerlo. L'angolo si è strappato quando l'hai tirata via dalla molletta, in camera di Ludo: dovrebbe essere ancora lì. La penna verde quella sera girava per il tavolo, di chi fosse non lo ricordi.

## Novembre 2021
Chi aveva bisogno di soldi? Tu avviavi Baitly: i primi ventimila euro li ha messi tuo padre, ed è vero. Anche Vale e Sasha stavano per aprire un'attività. Sasha ad aprile ti aveva chiesto duecento euro in prestito, e a dicembre ti ha detto che apriva uno studio con i soldi di famiglia. Puoi dirlo quando ti serve.

## Il ripostiglio
Qualcuno potrebbe averti sentito mentre dettavi. Sarebbe il tuo alibi, e la fine di BaitBot.
"""
PRIV["atto3"]["vale"] = """
## La tazza
A settembre Sasha ti ha regalato una tazza dello studio Respira. Il logo è **un piccolo sole disegnato a mano**, con otto raggi. Per ora è solo una tazza. Se nell'ultima perquisizione salta fuori un sole uguale, dillo a tutti.

## La camera di Ludo
Quando Alex ha tirato via la lettera dalla molletta hai sentito uno strappo. Se vuoi dirlo, è vero.

## Novembre 2021
Stavi per aprire la pasticceria, con un mutuo della banca. Se guardano te, dillo.

!g **Una domanda per te**, a Sasha: «Tu i soldi per lo studio da dove li hai presi?»
"""
PRIV["atto3"]["gabri"] = """
## Il video
Il telefono si è riacceso e hai guardato il video. I primi secondi sei tu che attacchi la stufetta. Poi quasi solo pavimento. **Alle 18:54**, mentre torni indietro di corsa dal salotto, la luce si alza per due secondi e si vede il tappeto davanti alla stufa: **un cuscino, un paio di cuffiette appoggiate sopra, nessuno.**

Nello stesso momento si sentono due cose:

- dall'ingresso, la voce bassa di **Fede**: «Ma dove le ha messe…»;
- più lontano, appena un filo, **da sotto il pavimento**, un coperchio di latta che cade.

**Alle 18:55**, mentre corri in corridoio, al piano di sopra:

- dalla camera di Ludo, la voce di **Vale**: «Ma dove l'ha messo…»;
- da dietro la porta del ripostiglio, la voce di **Alex**, lenta e gentilissima: «Buonasera, sono BaitBot, come posso aiutarti?»

!w **DEVI raccontarlo a tutti, ma per ultimo**: quando gli altri hanno detto i loro «DEVI» e ne avete discusso, subito prima della perquisizione. Che cosa si vede alle 18:54, quali voci si sentono, e dove. Fino ad allora di' soltanto che il telefono si sta caricando. Le parole esatte di Alex puoi tenerle per te. I primi secondi del video, se vuoi, tienili per te. Sulla canzone puoi continuare a tacere.
"""
PRIV["atto3"]["dani"] = """
## La mano di Ludo
Non si doveva toccare niente. Prima del dolce però hai steso una coperta su Ludo e gli hai aperto la mano destra. Nella piega del pollice era rimasto **un angolo di carta strappata, con un trattino di inchiostro verde**.

!w **DEVI dirlo a tutti** prima della perquisizione.
"""
PRIV["atto3"]["fede"] = """
## Alle 16:00
Portando in casa la legna hai sentito Alex chiedere a Ludo: «Il Fondo stanotte lo dividiamo, vero?» Ludo ha riso: «Il Fondo? Vedrai a mezzanotte.»

!w **DEVI dirlo a tutti** prima della perquisizione, se non l'hai già fatto. Che cosa vuol dire, decidetelo voi.

## Quello che cercavi
Se salta fuori che durante il blackout frugavi nelle giacche, puoi ammettere che cercavi un mazzo di chiavi. Perché le avevi tu, e che cosa ci facevi, è ancora il tuo segreto.

## Altri rumori
Dopo i due tonfi non ne hai notati altri: avevi la testa tra le giacche e borbottavi. E prima delle 18:50 eri in bagno, con l'acqua aperta.
"""
PRIV["atto3"]["sasha"] = """
## Cosa può ancora uscire
Gabri durante il blackout girava con una luce e un telefono: potrebbe avere un video. E in salotto c'è un pezzo della tua lettera, in verde e con un piccolo sole: lo stesso dello studio Respira.

## Come difenderti
- **Alex è la tua via d'uscita**: voleva il Fondo, ha tredici minuti vuoti e la sua lettera se l'è messa in tasca. «Ludo parla di una confessione del 2016. Vediamo la tua, Alex.» Se manca un angolo, guardalo e non dire niente.
- **L'inchiostro verde**: «Quella penna ha girato per tutto il tavolo.» Se esce la lettera bruciata: «Le parole le ho scritte io, e allora? La busta è rimasta aperta sul tavolo tutta la sera. E chi ha ucciso Ludo ha bruciato la mia lettera per incastrarmi.» Non parlare di carta bruciata prima che la trovino.
- **I soldi**: «Nel 2022 abbiamo aperto un'attività in tre: io, Alex e Vale. Chiedete a tutti e tre.»
- **Se dicono che il tappeto era vuoto**: «Ero sul divano, in fondo. Davanti alla stufa si scoppiava. Non l'ho detto perché suonava male.»

## L'arringa
Accusa qualcuno con decisione e scrivi quel nome sulla tua scheda. Se vuoi confessare, aspetta che tutte le schede siano nella ciotola: vale la missione «Il finale».
"""

# ---------------------------------------------------------------------------
# FINALE
# ---------------------------------------------------------------------------
FINALE_SHARED = """
È mezzanotte. La diretta di Scheletri non è mai partita.

!w **Prima di tutto** prendete le schede dalla ciotola, leggete ad alta voce solo i nomi accusati e contate i voti. Se chi è colpevole vuole confessare, può farlo prima o dopo lo spoglio. Poi aprite la soluzione.

<div data-w="reveal"></div>
"""

FINALE_REVEAL = """
<p class="big">Ha ucciso Ludo:<br>Sasha Moretti</p>

Sasha, se non l'hai già raccontato, adesso tocca a te. Poi qualcun altro legga il resto.

## Il movente
Nel 2016 fu Sasha a creare il portafoglio del Fondo e a scrivere le dodici parole. Prima di chiudere la busta le fotografò, e lo confessò nella lettera per la capsula. Nel novembre 2021, con un burnout e molti debiti, svuotò il Fondo: circa 45.000 euro. Con quei soldi aprì lo studio Respira. A dicembre Ludo controllò il saldo per preparare la puntata e lo trovò a zero. Aprì la capsula, lesse la lettera e diede a Sasha un ultimatum: alle 18:45 in cantina.

## Come è andata
- 18:46. Sasha scende in cantina mentre Fede è in bagno. Ludo chiede di chiudere la porta: Sasha toglie il ferro da stiro che la tiene aperta, lo porta giù, come vuole Ludo, e lo posa per terra.
- 18:47. Blackout: è la stufetta di Gabri. Ludo e Sasha discutono a bassa voce alla luce del telefono di Ludo. Fino alle 18:50 Fede è in bagno con l'acqua aperta e non li sente.
- 18:51. Ludo si volta verso lo scaffale. Sasha prende il ferro e lo colpisce due volte da dietro. Di sopra Fede ha smesso di imprecare e fruga nelle giacche in cerca delle sue chiavi: sente i tonfi e pensa a qualcuno che inciampa.
- Dalle 18:52 alle 18:57. Il telefono è rimasto sotto Ludo. A tentoni Sasha sistema la scena, strappa la propria lettera dalla mano di Ludo. Nella scatola c'è anche la busta verde, scritta da Sasha: al buio non si trova, quindi prende tutta la scatola. Il coperchio cade: è il rumore nel video di Gabri.
- 18:58. Sasha passa accanto a Fede senza rispondere e va in salotto. Alla luce della stufa trova la busta verde e la brucia con la lettera e lo straccio. La puzza si confonde con la ciabatta bruciata e il palo santo. La scatola finisce nel sottoscala.
- 19:03. Torna la luce. Sasha si siede sul tappeto. Alle 19:05 Vale trova Sasha in meditazione.

## Come ci si arrivava (se è già tutto chiaro, saltate)
- **Il video di Gabri.** Alle 18:54 in cantina cade il coperchio: chi ha ucciso è ancora lì sotto. Nello stesso minuto il tappeto di Sasha è vuoto e Fede parla all'ingresso. Un minuto prima Dani era in cucina con Gabri. Un minuto dopo, di sopra, si sentono Vale e Alex. Resta una persona.
- **Il sole.** È sulla tazza di Respira e sul foglio bruciato. La scrittura è quella del biglietto sul frigo.
- **Le lettere.** Nella scatola ne mancavano tre. Ludo ne aveva tolte due, e lo aveva scritto nella scaletta: quella di Gabri era nella cartellina, quella di Alex in tasca ad Alex. Il suo angolo è rimasto sotto la molletta, quindi quello nella mano di Ludo veniva dalla terza lettera.
- **Perché non Alex.** Alle 16:00 voleva ancora dividere il Fondo: non sapeva che era vuoto. Era questo che Ludo doveva «dirgli a voce». Nel video si sente Alex rispondere a un cliente.

## I segreti degli altri
Scritto giusto: 2 punti. Giusto a metà: 1.

- **Alex**: BaitBot non è un'intelligenza artificiale. Risponde Alex, e di notte il cugino Ivano. (Basta aver scritto che dietro il bot c'è Alex.)
- **Dani**: non è vegan, mangia carne di nascosto (lo speck travestito da tofu).
- **Gabri**: «Neve a dicembre» l'ha scritta Ludo. (Il blackout non basta per la missione di Dani.)
- **Vale**: la Torta della Nonna premiata è quella surgelata del discount.
- **Fede**: da tre inverni vive di nascosto in questa baita. Da qui la bolletta di febbraio e i seimila euro. (Chi ha scritto che la affitta prende la metà.)
- **Il biglietto del latte d'avena** l'ha scritto Sasha.

## Il conteggio
**Scheda di voto.** +3 a chi ha accusato Sasha. +2 a chi ha indicato il movente (il Fondo svuotato, scoperto da Ludo). +1 per ogni prova giusta, fino a tre. Ognuna di queste vale da sola:

- l'alibi falso: alle 18:54 il tappeto era vuoto;
- per esclusione: nel video gli altri cinque sono tutti da un'altra parte;
- la lettera di Sasha, l'unica che manca, bruciata nella stufa;
- lo stesso sole sulla tazza e sul foglio bruciato, o la stessa scrittura sul biglietto del frigo;
- l'angolo di carta verde nella mano di Ludo;
- i soldi per lo studio, spuntati un mese dopo il furto del Fondo;
- i colpi con il ferro durante il blackout;
- la risalita delle 18:58 con la capsula.

**Fiuto.** +1 per l'Atto 1 e +1 per l'Atto 2 a chi nel verbale aveva indicato Sasha.

**Missioni.** A turno ognuno legge le proprie e dichiara quali ha completato. Sasha non prende punti dalla scheda né dal verbale, solo dalle missioni. Alex non ha ucciso nessuno: +1 a chi ha firmato la sua lettera d'intenti prima dell'Atto 3. A pari punti si vince insieme.

## Dopo
*Da leggere per ultimo, quando avete finito con i punti.*

- **Alex** fa la demo il 7 gennaio. Ivano risponde in maiuscolo, gli investitori la trovano una scelta di stile e firmano.
- **Dani** perde lo sponsor vegano e ne trova uno di salumi in una settimana.
- **Gabri** cede i diritti di «Neve a dicembre» alla famiglia di Ludo. Sul disco ora c'è scritto: testo e musica di Ludovico Zanardi.
- **Vale** smette di comprare torte surgelate e prova la ricetta di nonna Pina, trovata in cantina dietro i barattoli. Il sabato la coda è più corta.
- **Fede** riceve dalla madre di Ludo un contratto d'affitto per la baita: un euro al mese, in cambio della manutenzione.
- **Sasha** scende a valle all'alba, sul gatto delle nevi, con i carabinieri. Vende lo studio e restituisce il Fondo. La lettera che accompagna l'assegno è scritta in blu.
- **Ludo** aveva scritto la canzone «per una persona di questa stanza». Non ha mai detto per chi.
"""

# ---------------------------------------------------------------------------
# REPERTI (oggetti con cartellino)
# ---------------------------------------------------------------------------
REPERTI = {
    "O1": {"atto": "atto1", "title": "Reperto: la ciabatta bruciata", "html": """
Una ciabatta elettrica, nascosta nell'ingresso. La spina è stata staccata dal muro.

Una delle prese è annerita e mezza sciolta, e puzza ancora di plastica bruciata. È vuota: quello che c'era attaccato non è qui. Nelle altre ci sono ancora le spine di un phon, di una piastra e di un caricatore, e **l'alimentatore di una ring light**, con il cavo che penzola senza la lampada.
"""},
    "O2": {"atto": "atto2", "title": "Reperto: la capsula del tempo", "html": """
È la capsula del tempo: la scatola di latta dei biscotti, con il coperchio scritto a pennarello, «BANDA DELLA BAITA, NON APRIRE FINO AL 30/12/2026».

Era in cantina. Nella storia l'avete trovata nel sottoscala, tra il salotto e la scala per il piano di sopra, dietro le coperte. Il nastro adesivo del 2016 è secco e strappato lungo tutto il bordo.

Dentro ci sono i fogli **D3** e **D4**, e nient'altro. Nel 2016 ci avevate messo una lettera a testa, Ludo compreso, e la busta verde del Fondo.
"""},
    "O3": {"atto": "atto2", "title": "Reperto: il mazzo di chiavi", "html": """
Un mazzo di chiavi con un portachiavi di stoffa **rosso con una croce bianca**, di quelli che si comprano in montagna. Una chiave è uguale a quella della porta della baita: una copia, consumata dall'uso.

Nella storia era nella tasca di una giacca di Ludo, appesa in corridoio al piano di sopra. Eppure Ludo, arrivando, aveva detto che di chiavi ne esistono solo due.

Sul mazzo c'è anche una chiave piccola con un'etichetta scritta a mano: **«cassetta posta baita»**.
"""},
    "O4": {"atto": "atto2", "title": "Reperto: la vaschetta", "html": """
Una vaschetta vuota di **speck dell'Alto Adige, 500 grammi**, con dentro la pellicola appallottolata e un pezzetto di cotenna. Nella storia era infilata sotto un cuscino del salotto.

Insieme c'era un pezzo di stagnola con scritto a pennarello **«TOFU AFFUMICATO»**.
"""},
}
