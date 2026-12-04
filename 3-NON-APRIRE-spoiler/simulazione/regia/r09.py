# -*- coding: utf-8 -*-
from comune import *
trascr(open(os.path.join(HERE, "tmp_append.md"), encoding="utf-8").read())

trascr(f"""
---
## Atto 2 — Il secondo (21:35 circa)

*Il secondo arriva in tavola. Come da regole, tutto quello che è stato trovato va sul tavolo: P4 posa la ciabatta con il cartellino (MARMOTTA, leggibile da chiunque), P5 il biglietto del latte d'avena (D1), lo scontrino (D2) è già lì. Si apre la busta ATTO 2: dentro la parola d'ordine (SCHELETRI). Tocca a P4 leggere ad alta voce.*

**P4 (Fede)** *legge:*

{S.get("atto2_shared")}

*Ognuno legge in silenzio la propria parte privata dell'Atto 2.*
""")

D2_TAB = "Letto ad alta voce da P2 e lasciato sul tavolo (P2 l'aveva trovato in cucina, sotto il centrino della credenza):\n\n" + S.get("doc_D2")
for pk in ["P1", "P3", "P4", "P5", "P6"]:
    tel_append(pk, "[Visto] Documento D2, lo scontrino (sul tavolo)", D2_TAB)
tel_all("[Tavolo] Verbale, riga «Atto 1»", "Indicazioni al tre: P1→P2, P2→P3, P3→P2, P4→P2, P5→P2, P6→P2. A verbale (scritto da P1): **Sasha Moretti** — «Nessuno la vede tra le 18:35 e le 19:05; \"bagno\" nella finestra del colpo, non vista da Fede; chi risale dalla cantina alle 18:58 sa di palo santo; biglietto verde con \"namasté\".»")
tel_all("[Tavolo] Reperti e documenti sul tavolo all'arrivo del secondo", "- **O1**: vecchia ciabatta multipresa con " + S.tag("O1") + " (chiunque può inserire il codice nell'app, sezione Reperti).\n- **D1**: il biglietto del latte d'avena (inchiostro verde, sole).\n- **D2**: lo scontrino MegaSconto con la scritta a penna blu.\n\nRegola (dall'app): «Alcune missioni chiedono di far sparire un reperto dal tavolo. Può farlo solo chi ha quella missione. Chi vede qualcuno prendere un reperto lo dice subito ad alta voce: il reperto torna sul tavolo e la missione fallisce. Contestazioni fatte più tardi non valgono.»")
tel_all("[Busta] ATTO 2 (aperta all'arrivo del secondo, vista da tutti)", S.get("busta_atto2"))
tel_all("[App] Atto 2. Dieci anni dopo — «Ad alta voce» (letto a tutti da P4)", S.get("atto2_shared"))
for pk, c in P.items():
    tel_append(pk, "[App] Atto 2 — «Solo per me» (parte privata)", S.get(f"priv_atto2_{c}"))

PRIV = {
 "P1": [("P3 (Vale)", "sottovoce, mentre si rimettono le sedie", "«Alex, la penna verde. Se Sasha ha scritto le dodici parole, lei il Fondo lo poteva svuotare quando voleva. E Ludo nella scaletta forse aveva anche lei. Tu nella foto mossa vedi altri nomi dopo il mio e quello di Dani? Anche solo un pezzo, una S?»")],
 "P3": [("P4 (Fede)", "sottovoce, mentre controllavi il forno (prima che P2 tirasse fuori lo scontrino)", "«Vale. Sparecchiando sei passata tre volte davanti alla credenza e alla dispensa, l'ha notato pure Alex. Il foglio che manca ce l'hai tu? Non ti chiedo cosa c'è scritto. Ti chiedo solo sì o no. Se è roba tua di pasticceria, ti capisco. Ma se no, dimmelo, che allora è qualcun altro e mi muovo.»")],
}
READER = {"P4": "\n- **Hai letto tu** ad alta voce il testo dell'Atto 2."}
OWNTAB = {"P4": "\n- Hai posato tu la ciabatta (O1) sul tavolo.", "P5": "\n- Hai posato tu il biglietto (D1) sul tavolo.", "P2": "\n- Lo scontrino (D2) l'hai messo tu sul tavolo, aperto, leggendolo a tutti."}

for pk in P:
    pv = PRIV.get(pk, [])
    priv = "\n".join(f"- Da **{a}** ({how}):\n  {txt}" for a, how, txt in pv) if pv else "- Nessun messaggio privato per te."
    body = f"""
## Esito del round 08
**Messaggi privati ricevuti:**
{priv}

**Verbale dell'Atto 1:** indicazioni P1→P2, P2→P3, P3→P2, P4→P2, P5→P2, P6→P2. A verbale: **Sasha Moretti** («Nessuno la vede tra le 18:35 e le 19:05; "bagno" nella finestra del colpo, non vista da Fede; chi risale dalla cantina alle 18:58 sa di palo santo; biglietto verde con "namasté"»).

Tutto il dialogo (compreso lo scontrino letto da P2) è in `trascrizione.md`.

## Cosa succede adesso (21:35 circa, il secondo)
- Arriva il secondo. Sul tavolo ci sono **O1** (la ciabatta, con il cartellino MARMOTTA: chiunque può inserirlo nell'app, sezione Reperti), **D1** (biglietto) e **D2** (scontrino).{OWNTAB.get(pk, "")}
- Si apre la busta **ATTO 2** (SCHELETRI).{READER.get(pk, "")} Il testo «Ad alta voce» è in `trascrizione.md` e nel tuo `telefono.md`.
- Ognuno legge in silenzio la propria **parte privata dell'Atto 2** (in fondo al tuo `telefono.md`).
- Da ora vale la regola «Prendere un reperto dal tavolo» (testo nel tuo `telefono.md`): se vuoi tentare, descrivi in `## AZIONI` come e in che momento; se vedi qualcuno farlo, devi dirlo subito.

## Cosa fare in questo round (si mangia il secondo)
- `## AD ALTA VOCE`: discussione libera.
- Le indicazioni «DEVI» dell'Atto 2 vanno eseguite entro la fine del secondo: hai tempo fino al round 10 compreso.
- `## PRIVATO A Px`, `## AZIONI` (anche: inserire codici, guardare reperti, tenere d'occhio il tavolo), `## DIARIO`.
- Piano: round 10 fine del secondo; round 11 **perquisizione di salotto e zona notte**; round 12 esame e **verbale dell'Atto 2**.
"""
    write_turno(pk, "09", "Atto 2, il secondo (apertura)", body)
print("ok")
