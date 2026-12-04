# -*- coding: utf-8 -*-
from comune import *
trascr(open(os.path.join(HERE, "tmp_append.md"), encoding="utf-8").read())

D1_SHOWN = "Mostrato a tutti da P5 alla fine della perquisizione (P5 l'ha trovato nel pensile alto sopra la credenza, dietro il barattolo delle tisane):\n\n" + S.get("doc_D1")
for pk in ["P1", "P2", "P3", "P4", "P6"]:
    tel_append(pk, "[Visto] Documento D1, il biglietto del latte d'avena", D1_SHOWN)
tel_append("P5", "[Trovato da te] Documento D1 (cucina, pensile alto sopra la credenza, dietro il barattolo delle tisane)", S.get("doc_D1") + "\n\nL'hai aperto (etichetta «Si apre dall'ATTO 1»), letto e mostrato a tutti. Ce l'hai in mano tu.")
tel_append("P2", "[Trovato da te] Documento D2 (cucina, credenza bassa, sotto il centrino più grande)", "Foglio piegato in tre chiuso con nastro, etichetta «Neve Rossa · documento — D2 — Si apre dall'ATTO 1». L'hai aperto e letto girata verso il lavello. Non l'hai annunciato. Ce l'hai in tasca.\n\n" + S.get("doc_D2"))
tel_append("P4", "[Trovato da te] Reperto O1 (ingresso, scarpiera, dentro lo stivale di gomma alto)", "Una vecchia ciabatta multipresa con " + S.tag("O1") + "\nHai inserito MARMOTTA nella sezione Reperti dell'app. L'app mostra:\n\n" + S.get("rep_O1") + "\n\n(L'oggetto fisico è una ciabatta qualunque: il testo dell'app descrive com'è nella storia.) Ce l'hai in mano tu.")

PRIV = {
 "P1": [("P3 (Vale)", "sottovoce, mentre vi incrociate vicino al frigo", "«D'accordo: zitti sulla camera e zitti su Gabri, per ora. La lettera la teniamo come asso. La mia \"cosa\"… uno scontrino. Roba di lavoro, una cavolata fiscale. Non chiedermi altro e io non ti chiedo cos'è il tuo \"1) ALEX…\", ok? Patto.»")],
 "P2": [("P6 (Gabri)", "un secondo vicino al lavello, mentre si sparecchiava", "«Sasha, io ho detto quello che ho visto, e l'ho detto con la torcia per terra fin dall'inizio, non ho mai giurato niente. Lo ripeto uguale se me lo chiedono. Però non mi metto d'accordo con nessuno per il verbale. Scusa.»")],
 "P3": [], "P4": [],
 "P5": [("P6 (Gabri)", "passandoti l'ultimo bicchiere", "«Non c'è altro, Dani. Il video, e la ciabatta che ho appena detto a tutti. Basta. Il patto regge, tranquillo.»")],
 "P6": [("P5 (Dani)", "sottovoce, mentre si sparecchiava, prima del timer", "«No, Gabri, giuro: la tua lettera non l'ho mai letta. Non so cosa c'è scritto. Ho detto \"la lettera nella capsula\" perché ognuno ci ha messo una cosa mai detta a nessuno, e Ludo ha detto \"le lettere non le ho lette, quasi tutte\". Tiravo a indovinare. Ma da come me lo chiedi… la tua è una di quelle che ha letto, vero?»")],
}
RES = {
 "P1": """- Frigorifero (fessura, fianchi, retro): niente. Cassetto degli elastici e candele: niente. Mobiletto dell'ingresso (due cassetti, fondo): niente.
- Arrivato alla scarpiera hai visto P4 tirare fuori una ciabatta con cartellino da uno stivale di gomma. Gli stivali e gli scarponi che hai controllato dopo: vuoti. Dispensa: niente.
- Hai visto P5 prendere un foglio da dietro il barattolo delle tisane, nel pensile dove avevi messo D1, e mostrarlo a tutti: il tuo D1 è stato trovato.
- Non hai notato altro.""",
 "P2": """- Frigorifero e cassetto degli elastici: niente.
- **Credenza bassa: sotto il centrino più grande (quello lontano dalla fruttiera) c'era un foglio piegato con l'etichetta «D2 — Si apre dall'ATTO 1».** L'hai preso, ti sei girata verso il lavello, l'hai aperto e letto (il testo è nel tuo `telefono.md`), e l'hai messo in tasca senza annunciarlo.
- Mentre eri alla credenza, P5 era proprio sopra di te al pensile alto: l'hai visto prendere un foglio piegato da dietro il barattolo delle tisane, leggerlo e mostrarlo (il biglietto del latte d'avena, ora visto da tutti). P5 era a mezzo metro da te mentre sollevavi il centrino: è molto probabile che ti abbia vista prendere il foglio.
- Pensili (dopo P5) e dispensa: niente.
- Il D2 è in tasca tua. Per le regole può restare con te fino all'arrivo del secondo; poi va sul tavolo.""",
 "P3": """- Cassetto degli elastici, cestino della differenziata, dispensa (entrambe le ante), fessura del frigo, pensili alti: **niente**. Quando sei arrivata ai barattoli delle tisane il foglio era già stato preso da P5.
- Hai tenuto d'occhio P2: ha cercato al frigo, nel cassetto, sotto i centrini della credenza, nei pensili e in dispensa. Tu eri alla dispensa, girata: non hai notato niente di particolare.
- Nessuno scontrino è stato annunciato.""",
 "P4": """- Giacche e giacconi (tasche, maniche, cappucci): niente, solo guanti e fazzoletti.
- **Scarpiera, stivale di gomma alto: dentro c'era una vecchia ciabatta multipresa con un cartellino (MARMOTTA).** L'hai annunciata («Ho trovato una cosa»), hai inserito il codice nell'app e letto il reperto (testo nel tuo `telefono.md`). La tieni tu fino all'arrivo del secondo.
- Cesto di vimini, mobiletto, dietro il frigo: niente.
- Fine del timer: annunciate solo due cose su tre (la tua ciabatta e il biglietto di P5). Il tuo **D2** non è stato annunciato. Poiché toccherebbe a te guidare la ricerca di un oggetto non trovato, hai dato un'occhiata alla credenza: **sotto il centrino grande il D2 non c'è più.** Qualcuno l'ha trovato e non l'ha detto. Non sai chi. Decidi tu se e cosa dirlo al tavolo.""",
 "P5": """- Frigorifero (dietro, sotto, sopra) e cassetto degli elastici: niente.
- **Pensile alto sopra la credenza, dietro il barattolo delle tisane: un foglio piegato «D1 — Si apre dall'ATTO 1».** L'hai aperto, letto e mostrato a tutti dicendo che non è tuo (testo nel tuo `telefono.md` e in trascrizione). Ce l'hai in mano tu.
- **Mentre eri sul pensile, proprio sotto di te P2 ha sollevato il centrino grande della credenza e ha preso un foglio piegato con un'etichetta; si è girata verso il lavello, l'ha aperto, l'ha letto e se l'è messo in tasca. Non l'ha annunciato.** Nessun altro sembrava guardare.
- Tasche dei giacconi e cesto di vimini: niente.
- Il tuo O1 l'ha trovato P4 (l'ha detto lui).""",
 "P6": """- Frigorifero, cassetto degli elastici, dispensa, mobiletto dell'ingresso, cesto di vimini: **niente**.
- Hai visto P5 trovare e mostrare il biglietto del latte d'avena e P4 trovare la ciabatta. P3 ha cercato normalmente tra cassetti, cestino e dispensa; nessuno è andato dritto a colpo sicuro, a parte P5 che è salito sul pensile.""",
}

for pk in P:
    pv = PRIV[pk]
    priv = "\n".join(f"- Da **{a}** ({how}):\n  {txt}" for a, how, txt in pv) if pv else "- Nessun messaggio privato per te."
    body = f"""
## Esito del round 07 — la perquisizione
**Messaggi privati ricevuti (prima e durante la perquisizione):**
{priv}

**Cosa hai trovato e visto tu:**
{RES[pk]}

**Cosa sanno tutti:** P4 ha trovato una ciabatta con cartellino in uno stivale della scarpiera; P5 ha trovato nel pensile il biglietto del latte d'avena e l'ha mostrato. L'app parlava di 3 cose: la terza non è stata annunciata. Il dialogo è in `trascrizione.md`.

## Cosa succede adesso (21:25 circa, tra il primo e il secondo)
Il secondo sta per uscire dal forno. È il momento di esaminare quello che si è trovato e di fare il **verbale dell'Atto 1**.
- Chi ha trovato qualcosa può tenerlo per sé fino all'arrivo del secondo (round 09), oppure mostrarlo o leggerlo adesso. Quando arriva il secondo, tutto va sul tavolo.
- `## AD ALTA VOCE`: discussione su ritrovamenti, biglietto, ciabatta, e quello che vuoi.
- `## AZIONI`: **obbligatorio** `VERBALE: indico Px` (al tre, il nome più indicato va a verbale con il motivo in una riga; pari merito = tutti i nomi). Puoi aggiungere il motivo che proporresti. Altre azioni facoltative (mostrare, leggere ad alta voce, tenere in tasca...).
- `## PRIVATO A Px` e `## DIARIO` come sempre.
- Prossimo round (09): arriva il secondo, gli oggetti vanno sul tavolo, si apre la busta dell'Atto 2.
"""
    write_turno(pk, "08", "Atto 1, esame dei ritrovamenti e verbale", body)
print("ok")
