# -*- coding: utf-8 -*-
from comune import *
t = open(os.path.join(HERE, "tmp_append.md"), encoding="utf-8").read().replace("{D5}", S.get("doc_D5"))
trascr(t)

D5 = S.get("doc_D5")
for pk in ["P1", "P2", "P4", "P5", "P6"]:
    tel_append(pk, "[Sentito/visto] Documento D5, letto ad alta voce da P3 (trovato sotto il materasso del letto a castello)", D5)
tel_append("P3", "[Trovato da te, guidata da P5] Documento D5 (camera col letto a castello, letto di sotto, sotto il materasso)", D5 + "\n\nL'hai letto ad alta voce a tutti, dall'inizio alla fine. Ce l'hai in mano tu.")
tel_append("P6", "[Trovato da te] Documento D6 (salotto, dietro il grosso vaso nell'angolo, attaccato col nastro)", "Etichetta «Si apre dall'ATTO 3»: l'hai aperto e letto in silenzio. Ce l'hai in mano tu. Per le regole va sul tavolo prima delle arringhe.\n\n" + S.get("doc_D6"))
tel_append("P4", "[Azione riuscita] Il mazzo di chiavi O3", "Rimasto solo in cucina durante la perquisizione, hai preso il mazzo di chiavi dal tavolo coprendo il gesto con i piatti del dolce e l'hai infilato nella tasca davanti dei jeans. **Nessuno ti ha visto.**")

PRIV = {
 "P3": [("P1 (Alex)", "sottovoce, alzandosi da tavola", "«Sì, la penna era di Sasha, gliel'avevo presa io. E ti ricordi il 2021? Mi aveva chiesto duecento euro, poi a dicembre ha aperto lo studio. Combacia al giorno col telefono di Ludo. Per me è chiusa. Grazie per la fetta, era buonissima. Anche se non mi dirai mai da dove viene.»")],
 "P5": [("P4 (Fede)", "sottovoce, mentre gli altri si alzavano", "«Dani, grazie per il blackout, davvero. Il Fondo no, non l'ho toccato, hai sentito Ludo: \"le\". Le chiavi le ho, sì, e c'è una storia mia sotto che non c'entra niente coi soldi né col morto. Non chiedermela dritta davanti a tutti, ti prego. Te la offro io una porchetta a Padova.»")],
}
RES = {
 "P1": "Cesto della legna, tappeto, vasetto di rame, comodini e materasso della camera grande, cameretta: niente.",
 "P2": "Tappeto (tutto il bordo), cesto della legna, vasetto di rame, cassettiera del corridoio, camera grande: niente. Il foglio dietro il vaso l'ha preso P6 al primo minuto: l'ha letto e lo tiene in mano.",
 "P3": "Tappeto, cesto della legna, vasetto di rame, cassettiera del corridoio, cameretta: niente. Poi, guidata da P5, hai trovato D5 sotto il materasso del letto a castello e l'hai letto ad alta voce a tutti (testo nel tuo `telefono.md`). Lo scontrino è ancora piegato nel tuo canovaccio.",
 "P4": "Sei rimasto in cucina e hai preso le chiavi: **riuscito, nessuno ti ha visto**. Dalla cucina hai sentito P6 dire «Trovato» dal salotto, poi P5 guidare e P3 leggere ad alta voce il foglio trovato sotto il materasso.",
 "P5": "Cesto della legna, tappeto, vasetto di rame, camera grande, cameretta: niente. Il tuo D5 non l'aveva trovato nessuno: hai guidato tu e l'ha trovato P3, che l'ha letto ad alta voce.",
 "P6": "Hai preso il foglio dietro il vaso (P4 non l'ha reclamato) e l'hai letto in silenzio: è nel tuo `telefono.md`. Ce l'hai in mano. Cesto della legna, tappeto, vasetto, camera grande: non ci sei arrivato con calma, ma intanto gli altri non hanno trovato niente lì.",
}
for pk in P:
    pv = PRIV.get(pk, [])
    priv = "\n".join(f"- Da **{a}** ({how}):\n  {txt}" for a, how, txt in pv) if pv else "- Nessun messaggio privato per te."
    body = f"""
## Esito del round 14 — la perquisizione
**Messaggi privati ricevuti:**
{priv}

**Cosa hai trovato e visto tu:** {RES[pk]}

**Cosa sanno tutti:** P6 ha preso il foglio dietro il vaso (non l'ha ancora letto ad alta voce). P3 ha trovato, guidata da P5, il foglio sotto il materasso del letto a castello e l'ha letto ad alta voce (D5: testo nel tuo `telefono.md` e in `trascrizione.md`). Tornati in cucina, **il mazzo di chiavi non è più sul tavolo**; P4 è rimasto in cucina per tutta la perquisizione. Domanda aperta di P6 a tutti: «Qualcuno di voi aveva letto la mia lettera del 2016 prima di stasera, prima delle 18:45? Sì o no.»

## Cosa succede adesso (22:50 circa, fine del dolce)
- Ultimo giro di discussione del dolce. Poi il **verbale dell'Atto 3**.
- Quello che si è trovato va sul tavolo **prima delle arringhe** (cioè entro l'inizio del prossimo round).
- Le indicazioni «DEVI» dell'Atto 3 vanno completate entro la fine di questo round.
- `## AD ALTA VOCE`, `## PRIVATO A Px`, `## DIARIO` come sempre.
- `## AZIONI`: **obbligatorio** `VERBALE: indico Px`. Altre azioni facoltative (leggere, mostrare, mettere sul tavolo...). La regola «Prendere un reperto dal tavolo» vale fino alla Rivelazione.
- Prossimo round (16): **arringhe** (un minuto a testa: chi accusi e perché) e **voto** (scheda: colpevole +3, movente +2, come o una prova +1; sul retro le risposte richieste dalle tue missioni). Poi si apre la busta finale.
"""
    write_turno(pk, "15", "Atto 3, discussione finale e verbale", body)
print("ok")
