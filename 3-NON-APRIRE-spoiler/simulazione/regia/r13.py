# -*- coding: utf-8 -*-
from comune import *
trascr(open(os.path.join(HERE, "tmp_append.md"), encoding="utf-8").read())

D34 = S.get("doc_D3") + "\n\n" + S.get("doc_D4")
trascr(f"""
---
## Atto 3 — Il dolce (22:25 circa)

*Arriva il dolce: la torta di P3, con lo zucchero a velo. Tutto quello che è stato trovato va sul tavolo: P1 posa la vaschetta (O4, cartellino ERMELLINO), P5 il mazzo di chiavi (O3, cartellino CAMOSCIO), P6 apre la scatola di latta (O2, cartellino STAMBECCO) e stende accanto i due fogli che c'erano dentro (D3 e D4). Chiunque può leggerli.*

> *I fogli della scatola, ora sul tavolo:*

{D34}

*Si apre la busta ATTO 3: dentro la parola d'ordine (MEZZANOTTE). Tocca a P1 leggere ad alta voce.*

**P1 (Alex)** *legge:*

{S.get("atto3_shared")}

*Ognuno legge in silenzio la propria parte privata dell'Atto 3.*
""")

tel_append("P6", "[App] Reperto O2 (codice STAMBECCO) e i fogli dentro la scatola", "Hai inserito STAMBECCO nella sezione Reperti. L'app mostra:\n\n" + S.get("rep_O2") + "\n\nHai aperto la scatola e letto i due fogli (etichetta «Si apre quando la scatola viene trovata (ATTO 2)»):\n\n" + D34)
tel_append("P5", "[Trovato da te, guidato da P2] Reperto O3 (bagno di sopra, mobiletto, cassetto in basso, sotto gli asciugamani)", "Un mazzo di tre vecchie chiavi su un anello con un portachiavi di plastica e " + S.tag("O3") + "\nHai inserito CAMOSCIO nella sezione Reperti. L'app mostra:\n\n" + S.get("rep_O3") + "\n\n(L'oggetto fisico è un mazzo di chiavi qualunque: il testo dell'app descrive com'è nella storia.)")
for pk in ["P1", "P2", "P3", "P4", "P5"]:
    tel_append(pk, "[Tavolo] I fogli della scatola di latta (D3 e D4), stesi da P6 all'arrivo del dolce", D34)
tel_all("[Tavolo] Verbale, riga «Atto 2»", "Indicazioni al tre: P1→P2, P2→P6, P3→P2, P4→P2, P5→P2, P6→P2. A verbale (scritto da P4): **Sasha Moretti** — «Unica senza alibi dalle 18:50 alle 18:58; ha scritto lei le dodici parole (busta verde col suo sole); capsula nascosta nel salotto dove era lei; carta bruciata nella stufa alle 19:05.»")
tel_all("[Tavolo] Reperti sul tavolo all'arrivo del dolce", "- **O1** ciabatta (MARMOTTA) · **O2** scatola di latta aperta (STAMBECCO) con **D3** e **D4** · **O3** mazzo di chiavi (CAMOSCIO) · **O4** vaschetta (ERMELLINO) · **D1** biglietto del latte d'avena · i tovaglioli-campione.\n- Lo scontrino **D2** non è sul tavolo.\n- I codici sono scritti sui cartellini: chiunque può inserirli nella sezione Reperti per leggere la scheda dell'oggetto.\n- Il foglio «Atto 3» (D6) è ancora dietro il vaso del salotto, chiuso.")
tel_all("[Busta] ATTO 3 (aperta all'arrivo del dolce, vista da tutti)", S.get("busta_atto3"))
tel_all("[App] Atto 3. Prima di mezzanotte — «Ad alta voce» (letto a tutti da P1)", S.get("atto3_shared"))
for pk, c in P.items():
    tel_append(pk, "[App] Atto 3 — «Solo per me» (parte privata)", S.get(f"priv_atto3_{c}"))

PRIV = {
 "P1": [("P5 (Dani)", "sottovoce, mentre guardavi il cartellino della vaschetta", "«Alex, qualunque cosa ci sia scritta sul cartellino, ricordati: la vaschetta è di Ludo. Il nostro patto vale ancora: niente salumi. Io ho firmato, eh. Se mi tieni fuori da questa storia, al verbale io non ti indico, mai.»"),
        ("P3 (Vale)", "sottovoce, porgendoti il piatto del dolce", "«Ssst. Non chiedermi niente sullo scontrino. Mangia il dolce e sorridi. Il verbale: Sasha. Ok?»")],
 "P5": [("P1 (Alex)", "sottovoce, passandoti un piatto da dolce", "«Dani, la vaschetta l'ho trovata io e non dico una parola, patto rispettato. Ma ha il cartellino e chiunque può leggerlo, quindi preparati. Io comunque cambio discorso, come promesso.»")],
}
OWN = {
 "P1": "Hai posato tu la vaschetta (O4) sul tavolo. **Hai letto tu ad alta voce il testo dell'Atto 3.**",
 "P2": "Hai guidato tu la ricerca delle chiavi (O3): le ha trovate P5.",
 "P3": "Lo scontrino è ancora piegato nel tuo canovaccio (o in tasca): nessuno ti ha vista.",
 "P5": "Seguendo le indicazioni di P2 hai trovato le chiavi (O3) e hai letto il reperto (testo nel tuo `telefono.md`); le hai posate sul tavolo.",
 "P6": "Hai letto il reperto della scatola e i due fogli (testo nel tuo `telefono.md`), poi li hai stesi sul tavolo.",
 "P4": "",
}
for pk in P:
    pv = PRIV.get(pk, [])
    priv = "\n".join(f"- Da **{a}** ({how}):\n  {txt}" for a, how, txt in pv) if pv else "- Nessun messaggio privato per te."
    own = f"\n- {OWN[pk]}" if OWN[pk] else ""
    body = f"""
## Esito del round 12
**Messaggi privati ricevuti:**
{priv}

**Verbale dell'Atto 2:** P1→P2, P2→P6, P3→P2, P4→P2, P5→P2, P6→P2. A verbale: **Sasha Moretti** («Unica senza alibi dalle 18:50 alle 18:58; ha scritto lei le dodici parole; capsula nel salotto dove era lei; carta bruciata nella stufa alle 19:05»).{own}

Tutto il dialogo è in `trascrizione.md`.

## Cosa succede adesso (22:25 circa, il dolce)
- Arriva il dolce. Sul tavolo ora ci sono tutti i reperti trovati, compresi i fogli D3 e D4 della scatola (il testo è nel tuo `telefono.md`; i codici dei cartellini sono leggibili da chiunque).
- Si apre la busta **ATTO 3** (MEZZANOTTE). Il testo «Ad alta voce» è in `trascrizione.md` e nel tuo `telefono.md`. Ognuno legge la propria **parte privata dell'Atto 3**.
- **Il telefono di Ludo**: chi vuole prova il PIN nell'app (capitolo Atto 3). Scrivi in `## AZIONI` una riga `PIN: ......` per ogni tentativo (6 cifre; massimo 3 tentativi per round dal tuo telefono; dopo 3 errori il tuo telefono si blocca per 2 minuti). Chi lo sblocca legge a tutti quello che trova.
- **La stufa**: l'Atto 3 dice che adesso si può guardare nella cenere. Nota dell'arbitro: la stufa della casa vera non contiene materiale di gioco (le Regole vietano di nascondere qualcosa lì dentro): se qualcuno la apre trova cenere vera e un ciocco tiepido. I fogli dell'Atto 3 si cercano con la perquisizione (prossimo round: zona notte e intorno alla stufa).
- Le indicazioni «DEVI» dell'Atto 3 vanno eseguite entro la fine del dolce (fino al round 15 compreso).
- `## AD ALTA VOCE`, `## PRIVATO A Px`, `## AZIONI`, `## DIARIO` come sempre. La regola «Prendere un reperto dal tavolo» vale fino alla Rivelazione.
- Piano: round 14 **perquisizione** (zona notte di nuovo e intorno alla stufa, 2 fogli); round 15 discussione e **verbale dell'Atto 3**; round 16 **arringhe** (un minuto a testa) e **voto**; poi Rivelazione.
"""
    write_turno(pk, "13", "Atto 3, il dolce (apertura e telefono di Ludo)", body)
print("ok")
