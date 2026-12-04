# -*- coding: utf-8 -*-
from comune import *
trascr(open(os.path.join(HERE, "tmp_append.md"), encoding="utf-8").read())

trascr(f"""
---
## Atto 1 — Il primo (20:45 circa)

*Arriva il primo in tavola. Si apre la busta ATTO 1: dentro la parola d'ordine (VALANGA). Ognuno la inserisce nell'app. Tocca a P6 leggere ad alta voce.*

**P6 (Gabri)** *legge:*

{S.get("atto1_shared")}

*Ognuno legge in silenzio la propria parte privata dell'Atto 1, mentre si mangia.*
""")

tel_all("[Tavolo] Verbale, riga «Prologo»", "Indicazioni al tre: P1→P6, P2→P4, P3→P2, P4→P2, P5→P2, P6→P2. A verbale (scritto da P3): **Sasha Moretti** — «Dice di essere stata in salotto dalle 18:40 alle 19:10, ma alle 18:52 Gabri lo trova vuoto e alle 18:58 qualcuno risale dalla cantina verso il salotto.»")
tel_append("P1", "[Tavolo] Lettera d'intenti", "Firma 1: **Vale Bonetti** (firmata da P3 alla fine dell'aperitivo). P2, P4, P5, P6 hanno detto di no.")
tel_all("[Busta] ATTO 1 (aperta all'arrivo del primo, vista da tutti)", S.get("busta_atto1"))
tel_all("[App] Atto 1. La cantina — «Ad alta voce» (letto a tutti da P6)", S.get("atto1_shared"))
for pk, c in P.items():
    tel_append(pk, "[App] Atto 1 — «Solo per me» (parte privata)", S.get(f"priv_atto1_{c}"))

PRIV = {
 "P1": [("P4 (Fede)", "sottovoce, vicino al frigo, prima del verbale", "«Alex, l'ho detto a tutti, non a te prima: niente favori. Dalle tre alle sei e mezza: arrivato, scarponi, legna, giro fuori a spalare davanti alla porta, poi doccia. Il quadro l'ho trovato perché ho appeso io il giaccone lì sopra, non perché sono un mago. Tu piuttosto: \"di sopra\" dove, esattamente? Corridoio, camera, bagno? Perché da su si sente la scala, l'hai detto tu. Alle sette meno due qualcuno l'ha salita o no?»")],
 "P2": [("P3 (Vale)", "sottovoce, passandoti davanti per prendere un grissino", "«Sasha, scusa eh, niente di personale. Ma Gabri dice che il salotto era vuoto. Se mi spieghi dov'eri alle sette meno dieci ti sto dietro, giuro. Per ora no.»")],
 "P3": [("P1 (Alex)", "sussurro, mentre riprende la penna dal tavolo", "«No, la foto è proprio mossa, dopo la riga di Dani non si legge niente, giuro. Solo le prime tre. Ma occhio: se ci chiedono diretto \"eravate insieme?\" io devo dire di sì, non posso dire che non ti ho vista. Della camera non parlo. Tu tieniti pronta a dire \"sì, eravamo su insieme, cercavamo ognuno roba nostra\". E firmami la lettera, dai, due secondi.»"),
        ("P2 (Sasha)", "passandoti accanto mentre si torna al tavolo, sottovoce", "«Hai sentito anche tu la cosa della legnaia, \"o paghi\". Fede ha un movente grosso come la baita. Al tre: Fede. Io sono con te.»")],
 "P4": [("P5 (Dani)", "sottovoce, mentre prende un grissino", "«Fede, ti dico la verità: ti ho sentito imprecare praticamente sempre, dalle sette meno dieci fino a quando è tornata la luce, e la luce che andava e veniva. Questo lo confermo a chiunque. Ma la frase precisa \"Ludo? Sei tu? Fammi luce\" non posso giurartela, non me la ricordo parola per parola, quindi non la dico. E la porta della cantina che cigola io dalla cucina non ci ho fatto caso. Quello che ti ho detto al tavolo è tutto quello che ho: ore sette meno sette, un cerchio rigido, \"scusa\", vaniglia.»")],
 "P5": [("P6 (Gabri)", "un attimo vicino al frigo, mentre gli altri guardano Fede", "«Dani, Alex me l'ha chiesto dritto chi ho visto, quindi ho dovuto dire che eri in cucina. Solo quello: che eri lì. Niente su cosa mangiavi, e non lo dico. Tu volevi una cosa vera: ero sceso perché la luce mi è saltata in faccia mentre giravo il video, ok? Fine. Sul resto, tu stai zitto su di me e io sto zitto sullo speck. Va bene?»")],
 "P6": [("P5 (Dani)", "un attimo vicino al frigo, mentre gli altri si preparano al verbale", "«Gabri, me l'hanno chiesto dritto in quattro, le regole mi obbligano. Però hai visto: ho detto subito che alle 18:53 eri con me in cucina e quindi non eri tu quello della cantina alle 18:58. Ti ho tirato fuori, non dentro. Tu continua a non dire niente su quello che hai sentito tu, e siamo pari davvero. E una cosa, da amico: \"Neve a dicembre\"… l'hai scritta tutta tu? Dimmi la verità, a me non frega niente, è solo che mi suona da 2016.»")],
}
EXTRA = {
 "P1": "La lettera d'intenti ha una firma: P3 (Vale Bonetti). P2, P4, P5 e P6 hanno rifiutato al tavolo.",
 "P2": "", "P3": "Hai firmato la lettera d'intenti di P1 (Firma 1).", "P4": "", "P5": "", "P6": "",
}
READER = {"P6": "\n- **Hai letto tu** ad alta voce il testo dell'Atto 1."}

for pk in P:
    pv = PRIV[pk]
    priv = "\n".join(f"- Da **{a}** ({how}):\n  {txt}" for a, how, txt in pv) if pv else "- Nessun messaggio privato per te."
    ex = ("\n- " + EXTRA[pk]) if EXTRA[pk] else ""
    body = f"""
## Esito del round 04
**Messaggi privati ricevuti (durante l'aperitivo):**
{priv}

**Verbale del Prologo:** indicazioni P1→P6, P2→P4, P3→P2, P4→P2, P5→P2, P6→P2. A verbale: **Sasha Moretti**, con il motivo «Dice di essere stata in salotto dalle 18:40 alle 19:10, ma alle 18:52 Gabri lo trova vuoto e alle 18:58 qualcuno risale dalla cantina verso il salotto.»{ex}

## Cosa succede adesso (20:45 circa, il primo)
- Arriva il primo. Si apre la busta **ATTO 1** (parola d'ordine VALANGA).{READER.get(pk, "")}
- P6 ha letto ad alta voce il testo dell'Atto 1 («La cantina»): è in `trascrizione.md` e nel tuo `telefono.md`.
- Ognuno legge in silenzio la propria **parte privata dell'Atto 1**: è in fondo al tuo `telefono.md`. Leggila con attenzione.
- Da adesso i reperti e i documenti con l'etichetta «Atto 1» si possono aprire, appena qualcuno li trova (la perquisizione di cucina e ingresso sarà nel round 07).

## Cosa fare in questo round (si mangia il primo)
- `## AD ALTA VOCE`: discussione libera sul referto, sulla cantina, sulle notifiche del telefono di Ludo, e su quello che vuoi.
- Le indicazioni «DEVI» dell'Atto 1 vanno eseguite entro la fine del primo: hai tempo fino al round 06 compreso.
- `## PRIVATO A Px`, `## AZIONI`, `## DIARIO` come sempre.
- Piano: round 06 discussione (fine del primo); round 07 **perquisizione** di cucina e ingresso (7 minuti, 3 cose da trovare); round 08 esame di quello che si trova e **verbale** dell'Atto 1.
"""
    write_turno(pk, "05", "Atto 1, il primo (apertura)", body)
print("ok")
