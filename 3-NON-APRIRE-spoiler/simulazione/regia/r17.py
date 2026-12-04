# -*- coding: utf-8 -*-
import re
from comune import *
R = os.path.join(SIM, "round")

def sec(pk, name):
    t = open(os.path.join(R, f"16-{pk}.md"), encoding="utf-8").read()
    m = re.search(r"## " + name + r"\s*\n(.*?)(?=\n## |\Z)", t, re.S)
    return m.group(1).strip() if m else ""

def clean_arringa(s):
    s = re.sub(r"^\*\(.*?\)\*\s*", "", s.strip())
    s = re.sub(r"^\(.*?\)\s*", "", s.strip())
    lines = [l.strip() for l in s.splitlines() if l.strip()]
    out = []
    for l in lines:
        l = re.sub(r"^- ", "", l)
        l = l.strip("«»")
        out.append(l)
    return " ".join(out)

ORDER = ['P2', 'P5', 'P6', 'P4', 'P3', 'P1']
parts = ["""
---
## Arringhe (23:00 circa)

*Ordine estratto (python random, seed 1795498629). Per ognuno parte il timer di un minuto.*
"""]
for pk in ORDER:
    a = sec(pk, "AD ALTA VOCE")
    a = re.sub(r"\*\((mi siedo|il timer suona; si ferma|mi siedo, braccia conserte)[^)]*\)\*", "", a)
    a = re.sub(r"\*\(arringa[^)]*\)\*", "", a)
    a = re.sub(r"\(arringa[^)]*\)", "", a)
    a = re.sub(r"\(timer, un minuto\)", "", a)
    a = re.sub(r"\(in piedi, canovaccio[^)]*\)", "", a)
    parts.append(f"\n**{who(pk)}** *(arringa)*:\n\n{a.strip()}\n")
parts.append("""
### Voto

*Ognuno compila la propria scheda di voto, la piega e la mette nella ciotola. Si scrive a testa bassa; P2 appoggia la scheda sul tavolo, al centro, per scrivere. Quando tutte le schede sono nella ciotola, qualcuno nota che il frammento bruciato (D6) non è più sul tavolo. Nessuno ha visto chi l'ha preso.*

---
## Rivelazione (23:15 circa)

*Si apre la busta FINALE: parola d'ordine DISGELO. Tocca a P3 leggere.*

**P3 (Vale)** *legge:*

""" + S.get("finale_shared") + """

### Spoglio delle schede

*Si prendono le schede dalla ciotola e si leggono ad alta voce, una per una (fronte).*
""")
for pk in ["P1", "P2", "P3", "P4", "P5", "P6"]:
    az = sec(pk, "AZIONI")
    m_c = re.search(r"colpevole \(\+3\):\s*\**(.+?)\**\s*$", az, re.M)
    m_m = re.search(r"Movente \(\+2\):\s*\**(.+?)\**\s*$", az, re.M)
    m_p = re.search(r"prova \(\+1\):\s*\**(.+?)\**\s*$", az, re.M)
    parts.append(f"- *Scheda di {SHORT[pk]}* — Colpevole: **{m_c.group(1).strip(' *')}**. Movente: {m_m.group(1).strip(' *')} Come/prova: {m_p.group(1).strip(' *')}\n")
parts.append("""
*Conteggio: sei voti su sei per Sasha Moretti, compresa la scheda di Sasha.*

*P3 preme il pulsante rosso «Voti letti: mostra la soluzione» e legge:*

> **Ha ucciso Ludo: Sasha Moretti**
>
> Sasha, adesso puoi confessare. Poi qualcun altro legga il resto.
""")
trascr("\n".join(parts))
open(os.path.join(HERE, "spoglio_check.md"), "w", encoding="utf-8").write("\n".join(parts))

REV = S.get("reveal")
tel_all("[Busta] FINALE (aperta dopo il voto)", S.get("busta_finale"))
tel_all("[App] Rivelazione — «Ad alta voce» (testo iniziale, letto da P3)", S.get("finale_shared"))
tel_all("[App] Rivelazione — dopo il pulsante «Voti letti: mostra la soluzione» (testo completo, visibile sul telefono di tutti)", REV)
tel_append("P2", "[Azione riuscita] Il frammento D6", "Durante la compilazione delle schede hai usato il D6 come appoggio, poi l'hai fatto scivolare dal bordo del tavolo sulle ginocchia e in tasca. **Nessuno ti ha vista** (tiro 0.45 contro probabilità 0.40: per poco). È nella tasca della tua felpa.")

MISS = {pk: S.get(f"priv_prologo_{c}").split("## Missioni")[1].split("> [Riquadro rosso]")[0].strip() for pk, c in P.items()}
for pk, c in P.items():
    extra = ""
    if pk == "P2":
        extra = "\n- **Tu per prima**: il testo ti invita a confessare. Puoi farlo (o no) all'inizio del tuo intervento."
    body = f"""
## Esito del round 16
- Arringhe fatte (ordine estratto: P2, P5, P6, P4, P3, P1). Tutte le schede sono nella ciotola. Dopo il voto il frammento D6 non è più sul tavolo; nessuno ha detto di aver visto chi l'ha preso.
- **Busta FINALE** aperta (DISGELO). P3 ha letto il testo iniziale; lo spoglio è in `trascrizione.md`: **sei schede su sei indicano Sasha Moretti**.
- P3 ha premuto il pulsante: «**Ha ucciso Ludo: Sasha Moretti.** Sasha, adesso puoi confessare. Poi qualcun altro legga il resto.» Il testo completo della Rivelazione (movente, come è andata, prove, i segreti di tutti, il conteggio, il «dopo») è nel tuo `telefono.md`: leggilo tutto.{extra}

## Cosa succede adesso (23:20 circa): RIVELAZIONE e CONTEGGIO DELLE MISSIONI
Dal testo della Rivelazione: «**Missioni.** A turno ognuno legge le proprie e dichiara quali ha completato. Si applica il criterio di verifica scritto in ciascuna. Il verbale e le schede di voto sono sul tavolo; gli oggetti da far sparire si mostrano adesso.»

Le tue missioni (dalla tua parte privata del Prologo):

{MISS[pk]}

## Cosa scrivere in `round/17-{pk}.md`
- `## AD ALTA VOCE`: le tue reazioni alla soluzione{" (e, se vuoi, la confessione)" if pk == "P2" else ""}; poi **leggi ad alta voce le tue quattro missioni e dichiara quali hai completato**, con le prove (oggetti tirati fuori dalla tasca, retro della scheda, verbale, conferme che chiedi agli altri). Puoi anche già confermare o contestare quello che sai delle missioni altrui (per esempio: «ti ho sentito ammettere…», «confermo di aver detto…»).
- `## AZIONI`: mostrare oggetti, firme, schede ecc.
- `## DIARIO`: impressioni sulla soluzione.
- Nel round successivo (18) ci saranno conferme e contestazioni incrociate e il tabellone finale.
"""
    write_turno(pk, "17", "Rivelazione e dichiarazione delle missioni", body)
print("ok")
