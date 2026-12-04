# -*- coding: utf-8 -*-
"""Funzioni comuni di regia per scrivere turni e aggiornare i telefoni."""
import os, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import strumenti as S
C = S.C
SIM = os.path.dirname(HERE)
P = {"P1": "alex", "P2": "sasha", "P3": "vale", "P4": "fede", "P5": "dani", "P6": "gabri"}
SHORT = {k: C.NAMES[v].split()[0] for k, v in P.items()}
PK = {v: k for k, v in P.items()}

def who(pk):
    return f"{pk} ({SHORT[pk]})"

def tel_append(pk, title, body):
    path = os.path.join(SIM, "giocatori", pk, "telefono.md")
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"\n---\n## {title}\n\n{body.strip()}\n")

def tel_all(title, body, only=None):
    for pk in (only or P):
        tel_append(pk, title, body)

def write_turno(pk, nn, fase, body):
    path = os.path.join(SIM, "giocatori", pk, "turno.md")
    head = f"# Turno di {pk} — Round {nn}: {fase}\n\n**Il tuo personaggio: {C.NAMES[P[pk]]}** (badge «{SHORT[pk].upper()}»).\n\n"
    tail = f"""

## Formato della tua risposta: `round/{nn}-{pk}.md`
Sezioni: `## AD ALTA VOCE` (battute al tavolo; puoi rivolgerti a più persone), `## PRIVATO A Px` (una sezione per destinatario: sussurro o foglietto; gli altri vedono solo che vi appartate), `## AZIONI` (gesti fisici: cercare, nascondere, prendere, mostrare, firmare, inserire codici nell'app, indicare al verbale...), `## DIARIO` (pensieri non detti, per la recensione).
Leggi solo la tua cartella e `trascrizione.md`. Lo schermo del telefono non si mostra: le informazioni si riferiscono a voce.
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(head + body.strip() + tail)

def trascr(text):
    with open(os.path.join(SIM, "trascrizione.md"), "a", encoding="utf-8") as f:
        f.write("\n" + text.strip() + "\n")
