# -*- coding: utf-8 -*-
from comune import *
trascr(open(os.path.join(HERE, "tmp_append.md"), encoding="utf-8").read())

O1 = "Hai inserito MARMOTTA (cartellino della ciabatta sul tavolo) nella sezione Reperti. L'app mostra:\n\n" + S.get("rep_O1")
for pk in ["P1", "P5", "P6"]:
    tel_append(pk, "[App] Reperto O1 (codice dal cartellino sul tavolo)", O1)
tel_all("[Tavolo] Campioni di scrittura", "Accanto al biglietto D1: un tovagliolo di P5 con «IO NON SONO STATO» in stampatello a matita; un tovagliolo di P1 con «namasté» in corsivo, penna del tavolo (blu).")

PRIV = {
 "P1": [("P3 (Vale)", "sottovoce, passandoti il pane", "«Alex, ho detto della camera di Ludo. Era l'unico modo, Sasha ci stava smontando l'alibi e col mio scontrino sul tavolo mi votavano. Ora tu conferma \"insieme, camera di Ludo, tutto il tempo\", e siamo blindati tutti e due. La cartellina e la lettera di Gabri ancora no, la teniamo. Ok?»"),
        ("P2 (Sasha)", "mentre le passi il pane, sottovoce", "«Alex. Ti manca la terza firma sulla lettera d'intenti, l'ho visto. Te la faccio. Subito, davanti a tutti, così fa scena. In cambio: al verbale dell'Atto 2 non indichi me. Non ti chiedo di difendermi, solo di puntare il dito da un'altra parte. Vale ha un movente e il suo alibi sei tu: lo sai meglio di me se è stata davvero a due metri tutto il tempo. Affare?»")],
 "P3": [("P1 (Alex)", "sottovoce, passandoti il pane", "«Ho ammesso la camera. Era l'unico modo per smontare Sasha sul nostro alibi, e l'app ormai l'ha detto. Della cartellina e di Gabri non ho detto niente, resta l'asso. Però se qualcuno mi chiede dritto \"cosa avete trovato?\", devo rispondere il vero, lo sai. Sulla foto: no, dopo Dani niente, nemmeno una S. Illeggibile davvero. E sullo scontrino: tranquilla, chi se ne frega delle torte surgelate, tu eri con me.»")],
 "P4": [("P3 (Vale)", "sottovoce", "«Fede, a proposito di prima: no, il foglio non ce l'avevo io. Ce l'aveva Sasha, l'hai visto. E occhio a lei con la stufa: alle 19:05 bruciava carta. Pensaci tu che sei del Soccorso Alpino e di stufe ne sai.»")],
 "P5": [("P6 (Gabri)", "passandoti il piatto del secondo", "«No, non l'ha nascosta nessun altro. Ero io, alle 19:10. Ma l'ho detto anche a voce adesso. E la tua domanda di prima, sulla lettera... sì, Ludo me l'aveva detto che l'aveva letta. Basta, non chiedermi cosa c'era scritto.»")],
}
ASKED = {
 "P1": "P2 ti accusa di voler le dodici parole; nessuno ti ha fatto domande nuove oltre a quelle a cui hai risposto.",
 "P2": "P4: «Alle 18:58 hai sentito qualcuno entrare in salotto?» e «le dodici parole le hai scritte tu?» (a questa hai risposto). P3: «Alle 19:05 dalla stufa usciva carta bruciata. Avevi appena messo dentro qualcosa?» (non hai ancora risposto). P1: scrivere «namasté» in corsivo su un tovagliolo.",
 "P3": "P5 e P6: la torta di stasera è tua o del discount? P2: cercavi lo scontrino in camera di Ludo?",
 "P4": "Nessuna domanda nuova diretta a te.",
 "P5": "P4: «Il pugno vuoto di Ludo poteva stringere una busta verde?» P6: «Eri in cucina alle 18:53?» P1: scrivere «namasté» in corsivo su un tovagliolo.",
 "P6": "Nessuna domanda nuova diretta a te (P1 e P5 ti chiedevano della ciabatta: hai risposto).",
}
EXTRA = {
 "P1": "Hai inserito MARMOTTA: il testo del reperto è nel tuo `telefono.md`. Nessuno ha toccato i reperti sul tavolo mentre li guardavi.",
 "P2": "La lettera d'intenti non è sul tavolo: P1 la tiene nella cover del telefono. Non hai potuto firmarla.",
 "P3": "Sei seduta accanto allo scontrino, con il cestino del pane vicino. Quasi tutti tengono d'occhio il tavolo.",
 "P4": "Dal tuo posto vedi il tavolo e la porta del salotto: nessuno è andato verso la stufa né ha toccato i reperti.",
 "P5": "Hai inserito MARMOTTA: il testo del reperto è nel tuo `telefono.md`. Il secondo è a base di carne (spezzatino con polenta).",
 "P6": "Hai inserito MARMOTTA: il testo del reperto è nel tuo `telefono.md`. Nessuno ha toccato i reperti.",
}
for pk in P:
    pv = PRIV.get(pk, [])
    priv = "\n".join(f"- Da **{a}** ({how}):\n  {txt}" for a, how, txt in pv) if pv else "- Nessun messaggio privato per te."
    body = f"""
## Esito del round 09
**Messaggi privati ricevuti:**
{priv}

**Domande rimaste rivolte a te:** {ASKED[pk]}

**Cosa noti:** {EXTRA[pk]}

Tutto il dialogo del secondo è in `trascrizione.md`.

## Cosa succede adesso (21:50 circa, si finisce il secondo)
- Ultimo giro del secondo. Le indicazioni «DEVI» dell'Atto 2 vanno eseguite **entro la fine di questo round**.
- `## AD ALTA VOCE`, `## PRIVATO A Px`, `## AZIONI`, `## DIARIO` come sempre. La regola «Prendere un reperto dal tavolo» vale sempre.
- Prossimo round (11): **perquisizione di salotto e zona notte** (salotto: divano, cuscini, poltrone, libreria, cesti, tende; zona notte: camere, bagno, corridoio, solo spazi comuni, niente valigie). 3 cose da trovare, 7 minuti. Ti chiederò di elencare in ordine fino a 5 punti precisi. Poi round 12: esame e **verbale dell'Atto 2**.
"""
    write_turno(pk, "10", "Atto 2, fine del secondo", body)
print("ok")
