# -*- coding: utf-8 -*-
import re
from comune import *
R = os.path.join(SIM, "round")
def sec(pk, name):
    t = open(os.path.join(R, f"17-{pk}.md"), encoding="utf-8").read()
    m = re.search(r"## " + name + r"\s*\n(.*?)(?=\n## |\Z)", t, re.S)
    return m.group(1).strip() if m else ""

def to_lines(pk, txt):
    out = []
    for l in txt.splitlines():
        l = l.strip()
        if not l:
            continue
        l = re.sub(r"^- ", "", l)
        m = re.match(r"^\*\((.*?)\)\*\s*(.*)$", l)
        if m and not m.group(2):
            out.append(f"*{pk} — {m.group(1)}*")
            continue
        out.append(f"**{who(pk)}:** {l}")
    return "\n\n".join(out)

p2 = sec("P2", "AD ALTA VOCE").splitlines()
p2 = [l for l in p2 if l.strip()]
conf = "\n".join(p2[:3])   # didascalia + confessione + battuta a Fede
rest2 = "\n".join(p2[3:])
REV = S.get("reveal")
REV_rest = REV.split("Poi qualcun altro legga il resto.", 1)[1].strip()

txt = "\n### La confessione\n\n" + to_lines("P2", conf) + "\n\n*P3 continua a leggere dal telefono il resto della Rivelazione:*\n\n" + REV_rest + "\n\n### Conteggio delle missioni\n\n"
for pk in ["P2", "P1", "P3", "P4", "P5", "P6"]:
    body = rest2 if pk == "P2" else sec(pk, "AD ALTA VOCE")
    txt += to_lines(pk, body) + "\n\n"
    az = sec(pk, "AZIONI")
    if az:
        txt += "*Gesti di " + who(pk) + ": " + " ".join(re.sub(r"^- ", "", l.strip()) for l in az.splitlines() if l.strip()) + "*\n\n"
txt = txt.replace("**P2 (Sasha):** *(silenzio; mi tolgo", "*(P2, in silenzio, si toglie").replace("*P2 — silenzio; mi tolgo la sciarpa grigia dalla sedia e me la rimetto al collo, poi sorrido storto*", "*P2, in silenzio, riprende la sciarpa grigia dalla sedia, se la rimette al collo e sorride storto.*")
trascr(txt)

ASK = {
 "P1": "P6 ti chiede di confermare ad alta voce di aver detto davanti a tutti di aver letto la sua lettera (missione 3 di Gabri).",
 "P3": "P6 ti chiede di confermare ad alta voce di aver detto davanti a tutti di aver letto la sua lettera (missione 3 di Gabri).",
}
for pk in P:
    body = f"""
## Esito del round 17
Tutti hanno letto le proprie missioni e dichiarato i risultati: è tutto in `trascrizione.md` (sezione «Conteggio delle missioni»). Riepilogo di quello che è stato dichiarato e mostrato:
- **P1 (Alex)**: 4/4 dichiarate (segreto mai ammesso; retro su Fede; lettera d'intenti con le firme di Vale e Dani mostrata; verbale Atto 1 senza Alex). Scheda 3+2+1.
- **P2 (Sasha)**: confessione. Missione 3 dichiarata riuscita (tira fuori il frammento D6 dalla tasca: nessuno l'aveva fermata); missioni 1, 2, 4 fallite. Ha votato sé stessa: chiede i 3+2+1 della scheda («contestatelo pure, poi decidiamo»).
- **P3 (Vale)**: 4/4 dichiarate (segreto mai ammesso «ad alta voce»; retro su Dani; scontrino tirato fuori dal canovaccio; verbale Atto 2 senza Vale). Scheda 3+2+1.
- **P4 (Fede)**: 4/4 dichiarate (segreto ammesso solo dopo il voto; retro su Vale; chiavi tirate fuori dalla tasca; verbale Atto 2 senza Fede). Scheda 3+2+1.
- **P5 (Dani)**: 4/4 dichiarate (speck ammesso solo dopo il voto; retro su Gabri; biglietto = Sasha; verbale Atto 2 senza Dani). Scheda 3+2+1.
- **P6 (Gabri)**: missioni 1, 2, 4 dichiarate; missione 3 «con il punto di domanda» (chiede ad Alex e Vale di confermare di aver detto ad alta voce di aver letto la sua lettera; dubbio su «prima di stasera»). Scheda 3+2+1.
{("- **Richiesta diretta a te:** " + ASK[pk]) if pk in ASK else ""}

Questioni aperte da decidere al tavolo (il gioco non le chiarisce):
1. **La scheda di P2**: il colpevole che vota sé stesso prende i 3+2+1? (La Rivelazione dice «+3 a chi ha accusato Sasha»; le Regole non vietano l'autovoto.)
2. **La missione 3 di P6**: conta la lettura fatta da Alex e Vale durante il blackout come «prima di stasera»?
3. Eventuali altre contestazioni (missioni «non ammettere il segreto», prese dal tavolo, retro delle schede).
4. In caso di parità in testa al tabellone, le Regole dicono solo «Vince chi ha più punti».

## Cosa scrivere in `round/18-{pk}.md`
- `## AD ALTA VOCE`: conferme e contestazioni sulle missioni degli altri (con il criterio di verifica scritto nella missione), il tuo parere sulle questioni aperte, le reazioni finali.
- `## AZIONI`: se vuoi, il tuo voto su ciascuna questione aperta (per esempio «Questione 1: sì/no»). L'arbitro decide a maggioranza, come farebbe il tavolo.
- `## DIARIO`: impressioni.
Dopo questo round l'arbitro compila il tabellone finale.
"""
    write_turno(pk, "18", "Conteggio: conferme, contestazioni e tabellone", body)
print("ok")
