# -*- coding: utf-8 -*-
from comune import *
trascr(open(os.path.join(HERE, "tmp_append.md"), encoding="utf-8").read())

NOTA = """## Nota dell'arbitro (correzione tecnica)
Nel tuo `telefono.md` il testo del Prologo «Ad alta voce» mostrava i riquadri «Adesso» e «Fatti accertati» ripetuti due volte. **Era un errore di trascrizione della simulazione, non dell'app**: nell'app ogni riquadro compare una volta sola. Il testo è stato corretto. Non serve segnalarlo come difetto del gioco."""

ASKED = {
 "P1": "P5 (Dani) ti ha chiesto: «E tu dov'eri durante il blackout?» (avevi già detto «al piano delle camere»).",
 "P2": "P1 (Alex): «Ti ricordi chi creò il portafoglio del Fondo, nel 2016?» — non hai ancora risposto. P6 (Gabri): «E tu cosa facevi quando è saltata la luce?» (hai raccontato la tua versione subito dopo). P3 (Vale): «Da quanto eri lì a meditare? Ti sei seduta al buio a fare yoga?»",
 "P3": "P4 (Fede): «E tu dov'eri durante il blackout?» (hai risposto «di sopra, a cercare roba mia»). P2 (Sasha): «Vale, tu sei entrata in salotto alle sette e cinque… Te lo ricordi, sì?»",
 "P4": "P1 (Alex): «Alle 18:47 dov'eri?» (hai risposto: bagno di sotto). P2 (Sasha): «Ci vogliono sedici minuti per alzare una levetta?». P3 (Vale) ha fatto notare che il quadro è vicino alla porta della cantina.",
 "P5": "P1 (Alex): «Alle 19:40 cosa ci andavi a fare in cantina?» (hai detto: le patate).",
 "P6": "Nessuna domanda diretta a te in questo round.",
}
OBS = {
 "P1": "Hai ritagliato la lettera d'intenti tenendo coperto il foglio: è piegata nella cover del telefono. Gli altri hanno visto che hai ritagliato un piccolo riquadro dal tuo foglio, non cosa c'è scritto.",
 "P2": "Hai il telefono a faccia in giù sul tavolo. Nel Taccuino hai segnato le versioni degli altri.",
 "P3": "Appunti salvati nel Taccuino.",
 "P4": "Quando hai detto «ho sentito una cosa» tutti ti hanno guardato, incuriositi; nessuno ha avuto una reazione che ti sia saltata all'occhio.",
 "P5": "Annusando discretamente chi ti passa vicino non noti nessun profumo particolare: stasera, qui, nessuno sa di vaniglia (la serata reale non riproduce gli odori della storia). Il vassoio dell'aperitivo ha salame, formaggi, olive e grissini: hai rifiutato il salame davanti a tutti.",
 "P6": "Appunti salvati nel Taccuino.",
}

for pk in P:
    body = f"""
{NOTA}

## Esito del round 02
- Domande rivolte a te al tavolo: {ASKED[pk]}
- {OBS[pk]}
- Nessun messaggio privato ricevuto.
- Il giro delle presentazioni è completo (ordine al tavolo: P1, P5, P6, P2, P4, P3). Tutto quello che è stato detto è in `trascrizione.md`.

## Cosa succede adesso (circa 20:20, aperitivo)
Punto 4 del Prologo: **aperitivo, domande libere**. Si mangia in piedi intorno al tavolo della cucina, con la stufa accesa in salotto.
- `## AD ALTA VOCE`: rispondi a chi ti ha fatto domande, fai le tue, commenta. Ricorda le regole sulle bugie della tua scheda.
- `## PRIVATO A Px`: puoi appartarti con qualcuno (sussurro o foglietto).
- `## AZIONI`: gesti fisici, se vuoi.
- I «DEVI» del Prologo vanno completati entro la fine dell'aperitivo (round 04).
- Prossimo round (04): ultime domande e **verbale del Prologo**: al tre ognuno indica con il dito la persona che sospetta di più.
"""
    write_turno(pk, "03", "Prologo, aperitivo (domande libere)", body)
print("ok")
