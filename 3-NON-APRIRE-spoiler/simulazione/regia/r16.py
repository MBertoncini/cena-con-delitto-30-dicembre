# -*- coding: utf-8 -*-
from comune import *
t = open(os.path.join(HERE, "tmp_append.md"), encoding="utf-8").read()
mod = "**P2 (Sasha):** *(a P6)* E il foglio che avevi in mano: messo sul tavolo come tutti, bene. Vale ha detto basta segreti. Vale per tutti, o solo per lei?\n\n"
assert mod in t
t = t.replace(mod, "")
orig = "**P2 (Sasha):** *(a P6)* E il foglio che hai in mano: mettilo sul tavolo come tutti, e leggilo ad alta voce. Vale ha detto basta segreti. Vale per tutti, o solo per lei?\n\n"
anchor = "*P6 è in piedi con il foglio dietro il vaso in mano. Non guarda nessuno.*"
t = t.replace(anchor, orig + anchor)
t = t.replace("{D6}", S.get("doc_D6"))
trascr(t)

for pk in ["P1", "P2", "P3", "P4", "P5"]:
    tel_append(pk, "[Tavolo] Documento D6, letto ad alta voce da P6 e posato sul tavolo", S.get("doc_D6"))
tel_all("[Tavolo] Verbale, riga «Atto 3»", "Indicazioni al tre: P1→P2, P2→P4, P3→P2, P4→P2, P5→P2, P6→P2. A verbale (scritto da P6): **Sasha Moretti** — «Ludo le aveva dato appuntamento alle 18:45 per il Fondo svuotato nel 2021; la sua lettera, l'unica sparita, è il frammento bruciato nella stufa.»")

PRIV = {
 "P1": [("P3 (Vale)", "sottovoce, mentre vi sedete per il verbale", "«Anche per me è chiusa. Sasha. Movente il Fondo e la lettera. Alle arringhe io dico la stufa e le 17:50. Tu dici i 45.000 e i duecento euro. Così ce la giochiamo bene.»")],
 "P4": [("P5 (Dani)", "sottovoce, mentre sistemi i reperti", "«Fede, non te l'ho chiesta dritta, hai visto. Le chiavi non le ho viste sparire e non dico niente. Il sacco a pelo in cantina a febbraio lo leggono tutti però, eh. La porchetta a Padova… facciamo seitan. E se qualcuno ti chiede dello speck, tu non hai sentito niente.»")],
}
for pk in P:
    pv = PRIV.get(pk, [])
    priv = "\n".join(f"- Da **{a}** ({how}):\n  {txt}" for a, how, txt in pv) if pv else "- Nessun messaggio privato per te."
    body = f"""
## Esito del round 15
**Messaggi privati ricevuti:**
{priv}

**Verbale dell'Atto 3:** P1→P2, P2→P4, P3→P2, P4→P2, P5→P2, P6→P2. A verbale: **Sasha Moretti**.
**Sul tavolo adesso:** O1 ciabatta, O2 scatola con D3 e D4, O4 vaschetta, D1 biglietto, D5 scaletta e lettera di Gabri, D6 frammento bruciato, i tovaglioli-campione. Mancano lo scontrino (D2) e il mazzo di chiavi (O3). Il testo di D6 è nel tuo `telefono.md`.

## Cosa succede adesso (23:00 circa): ARRINGHE e VOTO
Dal testo dell'Atto 3: **«Arringhe. Un minuto a testa: chi accusi e perché. Voto. Ognuno compila la scheda: chi (+3), perché (+2), come o una prova (+1). Sul retro le risposte richieste dalle missioni. Le schede piegate vanno nella ciotola. Poi si apre la busta finale.»**
Il timer dell'app ha il pulsante «1 min» per le arringhe.

## Cosa scrivere in `round/16-{pk}.md`
- `## AD ALTA VOCE`: la tua **arringa** (circa un minuto parlato, 120-170 parole): chi accusi e perché. Puoi anche non accusare nessuno, se è la tua scelta.
- `## AZIONI`: **obbligatorio**, la tua **scheda di voto**, in questo formato:
  - `SCHEDA — Il mio personaggio:` …
  - `Chi è colpevole (+3):` …
  - `Movente (+2):` …
  - `Come è andata o una prova (+1):` …
  - `RETRO (risposte richieste dalle missioni):` … (rileggi le tue missioni nel `telefono.md`, parte privata del Prologo, e scrivi qui tutto quello che una missione ti chiede di scrivere sul retro)
  - poi: «piego la scheda e la metto nella ciotola».
  Puoi aggiungere altre azioni fisiche (anche sui reperti del tavolo: la regola «Prendere un reperto dal tavolo» vale fino alla Rivelazione; se tenti qualcosa descrivi come e quando).
- `## PRIVATO A Px` e `## DIARIO` come sempre.
- Dopo questo round si apre la busta finale (Rivelazione): spoglio delle schede, soluzione, conteggio delle missioni.
"""
    write_turno(pk, "16", "Arringhe e voto", body)
print("ok")
