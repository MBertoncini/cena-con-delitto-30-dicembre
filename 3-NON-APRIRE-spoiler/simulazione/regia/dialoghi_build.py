# -*- coding: utf-8 -*-
import re, os, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
SIM = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from comune import P, SHORT, who

lines = open(os.path.join(SIM, "trascrizione.md"), encoding="utf-8").read().split("\n")
START = {1: 1, 2: 185, 3: 367, 4: 515, 5: 657, 6: 837, 7: 972, 8: 1062, 9: 1211, 10: 1364, 11: 1497,
         12: 1601, 13: 1753, 14: 2000, 15: 2122, 16: 2246, 17: 2365, 18: 2580}
TITLE = {1: "Arrivo, Regole, estrazione e nascondigli", 2: "Prologo — apertura e presentazioni", 3: "Prologo — aperitivo, domande libere",
         4: "Prologo — fine dell'aperitivo e verbale", 5: "Atto 1 — il primo", 6: "Atto 1 — fine del primo", 7: "Atto 1 — perquisizione (cucina e ingresso)",
         8: "Atto 1 — esame dei ritrovamenti e verbale", 9: "Atto 2 — il secondo", 10: "Atto 2 — fine del secondo", 11: "Atto 2 — perquisizione (salotto e zona notte)",
         12: "Atto 2 — esame dei ritrovamenti e verbale", 13: "Atto 3 — il dolce e il telefono di Ludo", 14: "Atto 3 — perquisizione (zona notte e stufa)",
         15: "Atto 3 — ultimi fogli e verbale", 16: "Arringhe, voto, apertura della Rivelazione", 17: "Rivelazione e dichiarazione delle missioni", 18: "Conteggio finale"}

HIDDEN = {
 1: ["Estrazione (python random, seed 1795476750): P1 Alex · **P2 Sasha (colpevole)** · P3 Vale · P4 Fede · P5 Dani · P6 Gabri.",
     "Nascondigli: P2 → O3 (chiavi) nel cassetto basso del mobiletto del bagno di sopra, sotto gli asciugamani. P3 → O2 (capsula con D3 e D4) in fondo alla cesta dei plaid del salotto. P5 → O1 (ciabatta) nello stivale di gomma della scarpiera; D5 (cartellina) sotto il materasso del letto a castello. P6 → O4 (vaschetta) sotto il cuscino della poltrona vicino alla libreria. P4 → D2 (scontrino) sotto il centrino grande della credenza. P1 → D1 (biglietto) nel pensile alto dietro il barattolo delle tisane; D6 (frammento) dietro il grosso vaso nell'angolo del salotto.",
     "Dalla stanza d'attesa tutti sentono la scala di legno durante i turni di P2 e di P5."],
 2: ["Ognuno legge la propria parte privata del Prologo. P2 scopre di essere la colpevole.",
     "Tutti gli obblighi «DEVI» del Prologo vengono eseguiti in questo giro."],
 4: ["Verbale del Prologo: Sasha (4 su 6)."],
 5: ["Durante il primo P4 tasta le tasche del proprio giaccone all'ingresso cercando le chiavi: non ci sono; nessuno lo nota (tiro 0.526 contro 0.25)."],
 7: ["Risoluzione (durate casuali, seed 1795478275): P4 trova O1 nello stivale al minuto 1,6; **P2 trova D2 sotto il centrino al minuto 2,3, lo legge e lo intasca senza dirlo**; P5 trova D1 nel pensile al minuto 2,7 e lo mostra a tutti.",
     "Chi vede P2 prendere D2: P5 sì (era sul pensile sopra di lei); P3, P6, P1 no (tiri 0.979, 0.771, 0.489).",
     "A fine timer P4 controlla il proprio nascondiglio: D2 è sparito."],
 11: ["Risoluzione (seed 1795480975): P6 trova O2 al primo punto e la porta chiusa in cucina; P4 nota D6 dietro il vaso (tiro 0.066), lo lascia; P1 trova O4 al minuto 4,1. Nessuno apre il mobiletto del bagno: O3 resta nascosto.",
     "**P3 prende lo scontrino D2 dal tavolo** con il canovaccio, sola in cucina dopo il passaggio di P6: probabilità di essere vista 25%, tiro 0.877 → nessuno la vede."],
 12: ["P2 guida la ricerca delle chiavi; le trova P5 (seed 1795481199). P6 apre la capsula e legge O2, D3, D4.",
      "Verbale dell'Atto 2: Sasha (5 su 6)."],
 13: ["PIN: P1, P3, P4, P5, P6 inseriscono 301216 al primo tentativo. P2 non prova. Legge P3 (seed 1795481404)."],
 14: ["P6 prende D6 dietro il vaso al minuto zero. Nessuno cerca nella camera col letto a castello: P5 guida, P3 trova D5 (seed 1795498314).",
      "**P4, rimasto solo in cucina, prende le chiavi O3 dal tavolo**: probabilità 15%, tiro 0.711 → nessuno lo vede."],
 15: ["Verbale dell'Atto 3: Sasha (5 su 6)."],
 16: ["**P2 fa sparire D6 dal tavolo** durante la compilazione delle schede (lo usa come appoggio, poi sulle ginocchia e in tasca): probabilità 40%, tiro 0.45 (seed 1795498626) → nessuno la vede.",
      "Retro delle schede: P1 «Fede dorme di nascosto nella baita (sacco a pelo in cantina) + debito di 6000 €»; P3 «Dani mangia carne di nascosto (speck/porchetta)»; P4 «Vale vende come sue le torte surgelate del discount»; P5 «Gabri: Neve a dicembre l'ha scritta Ludo; il blackout l'ha causato lui» e «biglietto: Sasha»; P6 «Alex: l'IA di Baitly è finta, c'è il cugino Ivano»; P2 nessuna risposta (ha votato sé stessa)."],
 18: ["Tabellone finale: Alex 12, Dani 12, Gabri 12, Vale 12, Fede 12, Sasha 2."],
}

def privates(nn):
    out = []
    for pk in P:
        f = os.path.join(SIM, "round", f"{nn:02d}-{pk}.md")
        if not os.path.exists(f):
            continue
        t = open(f, encoding="utf-8").read()
        for m in re.finditer(r"## PRIVATO A (P\d)[^\n]*\n(.*?)(?=\n## |\Z)", t, re.S):
            dest = m.group(1); body = m.group(2).strip()
            body = "\n".join("> " + l for l in body.splitlines())
            out.append(f"> **{who(pk)} → {who(dest)}**\n>\n{body}")
    return out

doc = ["""# Neve Rossa — la serata simulata, come copione

*Trascrizione integrale della simulazione: tutto quello che si è detto al tavolo, con i titoli delle fasi. Nei riquadri «In privato» ci sono i sussurri e i biglietti tra giocatori (testo integrale) e le azioni nascoste risolte dall'arbitro (nascondigli, ritrovamenti taciuti, prese dal tavolo, tiri di dado). Le parti lette dall'app e dai documenti sono riportate per intero dove sono state lette ad alta voce.*

*Giocatori: P1 Alex Ruggeri · P2 Sasha Moretti (colpevole) · P3 Vale Bonetti · P4 Fede Carraro · P5 Dani Ferrante · P6 Gabri Lanza.*
"""]
keys = sorted(START)
for i, nn in enumerate(keys):
    a = START[nn] - 1
    b = START[keys[i + 1]] - 1 if i + 1 < len(keys) else len(lines)
    chunk = "\n".join(lines[a:b]).strip("\n")
    if nn == 1:
        chunk = "\n".join(chunk.split("\n")[3:])  # salta l'intestazione originale
    chunk = re.sub(r"^## ", "### ", chunk, flags=re.M)
    chunk = re.sub(r"^#### ", "##### ", chunk, flags=re.M)
    chunk = chunk.replace("\n---\n", "\n")
    doc.append(f"\n---\n\n## {TITLE[nn]}  *(round {nn:02d})*\n\n{chunk}\n")
    box = []
    for h in HIDDEN.get(nn, []):
        box.append("> - " + h)
    pv = privates(nn)
    if box or pv:
        doc.append("\n> #### In privato — round %02d\n>" % nn)
        if box:
            doc.append("\n".join(box) + "\n>")
        if pv:
            doc.append("\n>\n".join(pv))
        doc.append("")
out = "\n".join(doc)
open(os.path.join(SIM, "dialoghi.md"), "w", encoding="utf-8").write(out)
print(len(out), out.count("In privato"))
