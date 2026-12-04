# -*- coding: utf-8 -*-
import re
from comune import *
R = os.path.join(SIM, "round")
def sec(pk, name):
    t = open(os.path.join(R, f"18-{pk}.md"), encoding="utf-8").read()
    m = re.search(r"## " + name + r"\s*\n(.*?)(?=\n## |\Z)", t, re.S)
    return m.group(1).strip() if m else ""
def to_lines(pk, txt):
    out = []
    for l in txt.splitlines():
        l = re.sub(r"^- ", "", l.strip())
        if l:
            out.append(f"**{who(pk)}:** {l}")
    return "\n\n".join(out)

txt = "\n### Conferme, contestazioni e decisioni del tavolo\n\n"
for pk in ["P1", "P3", "P6", "P4", "P5", "P2"]:
    txt += to_lines(pk, sec(pk, "AD ALTA VOCE")) + "\n\n"
TAB = """### Decisioni (a maggioranza, alzata di mano)

- *Questione 1 — la scheda di Sasha, che ha votato sé stessa, vale 3+2+1? **No** (5 contrari: P1, P3, P4, P5, P6; 1 favorevole: P2). Le restano i punti delle missioni.*
- *Questione 2 — la missione 3 di Gabri (lettura della lettera nel blackout = «prima di stasera») vale? **Sì** (5 favorevoli: P1, P3, P4, P5, P6; 1 contrario: P2). Alex e Vale confermano di averlo detto ad alta voce.*
- *Questione 3 — altre contestazioni: **nessuna**. Nessuno dichiara di aver sentito ammettere un segreto prima del voto; nessuno ha visto le prese dal tavolo.*
- *Questione 4 — parità: **vittoria ex aequo** tra chi ha il punteggio più alto (proposta unanime, con spareggi facoltativi scartati). P5 assegna per conto suo un «premio della critica» all'arringa di P2.*

### Tabellone finale

| Personaggio | Colpevole (+3) | Movente (+2) | Come (+1) | Missioni | Totale |
|---|---|---|---|---|---|
| Alex Ruggeri (P1) | 3 | 2 | 1 | 6 (segreto 2, Fede 2, firme 1, verbale Atto 1 1) | **12** |
| Dani Ferrante (P5) | 3 | 2 | 1 | 6 (segreto 2, Gabri 2, biglietto 1, verbale Atto 2 1) | **12** |
| Gabri Lanza (P6) | 3 | 2 | 1 | 6 (segreto 2, Alex 2, lettera 1, verbale Atto 1 1) | **12** |
| Sasha Moretti (P2) | 0 | 0 | 0 | 2 (farla franca 0, voti sbagliati 0, frammento 2, verbale Atti 2-3 0) | **2** |
| Vale Bonetti (P3) | 3 | 2 | 1 | 6 (segreto 2, Dani 2, scontrino 1, verbale Atto 2 1) | **12** |
| Fede Carraro (P4) | 3 | 2 | 1 | 6 (segreto 2, Vale 2, chiavi 1, verbale Atto 2 1) | **12** |

*Vincono ex aequo, con 12 punti, Alex, Dani, Gabri, Vale e Fede. Sasha chiude con 2.*

*Si brinda. Fuori la luna, la neve intatta. È passata la mezzanotte.*

---
*Fine della serata.*
"""
trascr(txt + TAB)

for pk in P:
    body = f"""
## Esito finale
Il tavolo ha deciso a maggioranza: la scheda di P2 (autovoto) **non** prende punti; la missione 3 di P6 **vale**; nessun'altra contestazione; **vittoria ex aequo**.

**Tabellone finale:** Alex 12 · Dani 12 · Gabri 12 · Vale 12 · Fede 12 · Sasha 2. Il dettaglio è in fondo a `trascrizione.md`.

## La partita è finita: ultima richiesta, la RECENSIONE
Scrivi due file (adesso puoi uscire dal personaggio e parlare come giocatore):

1. **`round/RECENSIONE-{pk}.md`** — recensione critica e dettagliata, **spoiler permessi**. Indicativamente:
   - voto complessivo da 1 a 10 e voti parziali (trama/giallo, personaggio, meccaniche, app e materiali, ritmo, divertimento);
   - cosa ha funzionato e cosa no, con esempi precisi della serata;
   - il tuo personaggio: equilibrio, segreto, missioni, obblighi «DEVI», quanto ti ha fatto giocare;
   - incongruenze, ambiguità, indizi troppo facili o impossibili, regole poco chiare, difetti di stampa o di app che hai notato;
   - proposte concrete di correzione;
   - una riga finale: lo consiglieresti a un gruppo di amici? A che condizioni?
2. **`round/RECENSIONE-{pk}-senza-spoiler.md`** — versione **senza spoiler**, per chi deve ancora giocare: niente nomi dei personaggi, niente colpevole, movente, indizi, segreti, oggetti specifici, esiti delle missioni o chi ha vinto. Solo esperienza generale, ritmo, divertimento, chiarezza delle regole e dei materiali, critiche alle meccaniche in termini astratti, voto 1-10.

Non serve scrivere `round/19-{pk}.md`.
"""
    write_turno(pk, "19", "Fine partita: recensione", body)

p = os.path.join(HERE, "stato.md"); s = open(p, encoding="utf-8").read()
s = s.replace("Round 18 — conferme/contestazioni e tabellone finale.", "PARTITA FINITA. In attesa delle recensioni (round/RECENSIONE-Pk*.md).")
s += """- R18 risolto: decisioni a maggioranza. Autovoto di Sasha: NO (5-1). Missione 3 di Gabri: SÌ (5-1). Nessun'altra contestazione. Parità: ex aequo.
- TABELLONE FINALE: Alex 12 (6+6), Dani 12 (6+6), Gabri 12 (6+6), Vale 12 (6+6), Fede 12 (6+6), Sasha 2 (0+2). Vittoria ex aequo di cinque innocenti.
- Missioni: Alex 4/4; Dani 4/4 (speck ammesso dopo il voto); Gabri 4/4 (M3 per decisione del tavolo); Vale 4/4; Fede 4/4 (sacco a pelo ammesso dopo il voto); Sasha 1/4 (+2 frammento).
"""
open(p, "w", encoding="utf-8").write(s)
print("ok")
