# -*- coding: utf-8 -*-
from comune import *

HID = {
 "P1": "**D1**: pensile alto della cucina più lontano dal piano cottura (sopra la credenza), ripiano alto, dietro il barattolo delle tisane. **D6**: salotto, dietro il grosso vaso di ceramica nell'angolo, fissato col nastro sul retro del vaso. Tutto fatto in meno di due minuti, nessuno ti ha visto.",
 "P2": "**O3**: bagno di sopra, mobiletto, terzo cassetto in basso, in fondo a destra sotto gli asciugamani piegati. Nessuno ti ha visto (ma la scala di legno scricchiola: dalla cucina si sente chi sale).",
 "P3": "**O2** (con D3 e D4 dentro): salotto, in fondo alla cesta dei plaid e delle coperte, sotto il primo plaid. La cesta è dall'altra parte del salotto rispetto alla stufa, accanto alla libreria. Nessuno ti ha visto.",
 "P4": "**D2**: cucina, credenza bassa, sotto il centrino più grande (quello lontano dalla fruttiera), steso piatto. Nessuno ti ha visto.",
 "P5": "**O1**: ingresso, scarpiera, ripiano basso, dentro lo stivale di gomma alto di destra. **D5**: camera con il letto a castello, letto di sotto, sotto il materasso, lato parete, verso i piedi. Nessuno ti ha visto (ma la scala di legno scricchiola: dalla cucina si sente chi sale).",
 "P6": "**O4**: salotto, poltrona vicino alla libreria, sotto il cuscino della seduta, spinta verso lo schienale. Nessuno ti ha visto.",
}
HEARD = {
 "P1": "Mentre aspettavi in cucina hai sentito scricchiolare la scala di legno durante i turni di P2 e di P5 (sono saliti al piano di sopra e poi riscesi). Durante il turno di P5 hai sentito anche aprire e chiudere qualcosa verso l'ingresso.",
}
for pk in ["P3", "P4", "P6"]:
    HEARD[pk] = HEARD["P1"]
HEARD["P2"] = "Mentre aspettavi in cucina hai sentito scricchiolare la scala di legno durante il turno di P5 (è salito al piano di sopra e poi risceso), e prima aprire e chiudere qualcosa verso l'ingresso."
HEARD["P5"] = "Mentre aspettavi in cucina hai sentito scricchiolare la scala di legno durante il turno di P2 (è salito al piano di sopra e poi risceso)."

DEVI = {
 "P1": "chiedere a P2 (Sasha): «Ti ricordi chi creò il portafoglio del Fondo, nel 2016?»",
 "P2": "raccontare con calma la tua versione del blackout",
 "P3": "dire, quando si parla del blackout: «Alle 19:05 ho visto Sasha in salotto che meditava.»",
 "P4": "chiedere a P3 (Vale): «E tu dov'eri durante il blackout?»",
 "P5": "chiedere a P1 (Alex): «E tu dov'eri durante il blackout?»",
 "P6": "chiedere a P2 (Sasha): «E tu cosa facevi quando è saltata la luce?»",
}

tel_all("[Busta] PROLOGO (aperta sul tavolo all'aperitivo, vista da tutti)", S.get("busta_prologo"))
tel_all("[App] Prologo — «Ad alta voce» (letto a tutti da P5)", S.get("prologo_shared"))
for pk, c in P.items():
    tel_append(pk, "[App] Prologo — «Solo per me» (parte privata)", S.get(f"priv_prologo_{c}"))

trascr(f"""
---
## Prologo — Aperitivo (20:05)

*Si apre la busta PROLOGO. Dentro: la parola d'ordine (TORMENTA) e un cartello a strisce gialle e nere. Ognuno la inserisce nell'app. P5 tocca «Ad alta voce» e legge a tutti.*

**P5 (Dani)** *legge:*

{S.get("prologo_shared")}

*P5 ritaglia il cartello «SCENA DEL CRIMINE — LA CANTINA» e lo attacca con il nastro alla porta della cantina, nell'ingresso. Poi ognuno si mette in disparte e legge in silenzio la propria parte privata.*
""")

for pk, c in P.items():
    reader = "\n- **Hai letto tu** ad alta voce il testo del Prologo e hai appeso il cartello alla porta della cantina." if pk == "P5" else ""
    extra = ""
    if pk == "P1":
        extra = "\n- La lettera d'intenti di Baitly è sul tuo foglio personaggio (in tasca): puoi ritagliarla quando vuoi."
    body = f"""
## Esito del round 01
- Nascondiglio registrato: {HID[pk]}
- {HEARD[pk]}

## Cosa succede adesso (20:05, aperitivo)
- Si apre la busta **PROLOGO**. La parola d'ordine è TORMENTA: ognuno la inserisce nell'app.{reader}
- P5 ha letto ad alta voce il testo «Ad alta voce» del Prologo (è nel tuo `telefono.md` e in `trascrizione.md`).
- Ognuno legge in silenzio la propria **parte privata del Prologo**: è in fondo al tuo `telefono.md`. **Leggila tutta con attenzione**: lì scopri se sei colpevole o innocente, il tuo segreto, le tue missioni e i tuoi obblighi.{extra}

## Cosa fare in questo round
Il Prologo dice (punto 3 di «Adesso»): **a turno ognuno legge ad alta voce il proprio «Chi sei» dalla scheda e dice dov'era quando è saltata la luce.**
- In `## AD ALTA VOCE` scrivi la tua presentazione (il testo «Chi sei» della tua scheda, che puoi leggere così com'è) e dove dici di essere stato durante il blackout (18:47–19:03), rispettando le regole sulle bugie. Puoi aggiungere una prima reazione al delitto o una prima domanda.
- Il tuo obbligo del Prologo: **DEVI {DEVI[pk]}**. Va fatto entro la fine dell'aperitivo: hai tempo fino al round 04 compreso, ma puoi farlo anche subito.
- Prossimi round: 03 aperitivo e domande libere; 04 ultime domande e **verbale** del Prologo (al tre ognuno indica chi sospetta di più).
"""
    write_turno(pk, "02", "Prologo, aperitivo (presentazioni)", body)
print("ok")
