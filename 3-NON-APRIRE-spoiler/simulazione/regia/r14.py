# -*- coding: utf-8 -*-
from comune import *
t = open(os.path.join(HERE, "tmp_append.md"), encoding="utf-8").read()
t = t.replace("{PHONE}", S.get("phone")).replace("*Silenzio. Poi tutti guardano P2.*", "*Silenzio.*")
trascr(t)
trascr("""
---
### Perquisizione dell'Atto 3 — zona notte e intorno alla stufa (22:40 circa)

*Il timer riparte: 7 minuti. Due fogli da trovare.*
""")

PH = S.get("phone")
for pk in ["P1", "P4", "P5", "P6"]:
    tel_append(pk, "[App] Il telefono di Ludo (PIN 301216: «Sbloccato!» anche sul tuo telefono)", PH)
tel_append("P3", "[App] Il telefono di Ludo (PIN 301216: «Sbloccato!»; l'hai letto tu ad alta voce a tutti)", PH)
tel_append("P2", "[Sentito] Il telefono di Ludo, letto ad alta voce da P3 (tu non hai provato il PIN)", PH)

def rep(pk, codes):
    for c in codes:
        code = C.REPERTI_CODES[c]
        tel_append(pk, f"[App] Reperto {c} (codice {code}, dal cartellino sul tavolo)", S.get("rep_" + c))
rep("P1", ["O3", "O2"]); rep("P2", ["O3", "O4", "O2", "O1"]); rep("P3", ["O4", "O3", "O1", "O2"]); rep("P4", ["O3", "O4"]); rep("P6", ["O3"])

PRIV = {
 "P1": [("P3 (Vale)", "sottovoce, mentre ti passa la fetta", "«Il verde, Alex. Rubavi la penna a Sasha nel 2016? Te lo ricordi a chi? Perché se era sua, la penna, torna tutto. E grazie per avermi coperta prima, sullo scontrino. Ti devo una fetta grande.»")],
 "P2": [("P1 (Alex)", "sottovoce, passandoti lo zucchero a velo", "«Sasha, ultima occasione da amico. La tua lettera manca dalla capsula. Cosa c'era scritto? Se me lo dici adesso, all'arringa lo dico io che me l'hai detto tu prima. Se no, lo dico lo stesso, ma senza \"prima\".»")],
 "P4": [("P5 (Dani)", "sottovoce, porgendoti lo zucchero a velo", "«Fede, io al tavolo ti ho difeso sul delitto, e continuerò: ti ho sentito per tutto il blackout. Ma le chiavi sono tue, è inutile che fai la faccia. Il Fondo l'hai toccato tu? Dimmelo a me, non lo dico in giro se non me lo chiedono dritto. Voglio solo capire se Ludo ti ricattava per il prestito o per i Bitcoin.»")],
}
OWN = {
 "P1": "Tu hai nascosto **D6** (dietro il vaso del salotto, già visto da tutti nell'Atto 2): non lo cerchi e non lo indichi.",
 "P5": "Tu hai nascosto **D5** in zona notte (camera col letto a castello, sotto il materasso di sotto): non lo cerchi e non lo indichi.",
}
EXTRA = {
 "P4": "La stufa: dentro cenere vera e un ciocco tiepido, nient'altro (come aveva avvisato l'arbitro).",
 "P3": "Hai letto tu ad alta voce il telefono di Ludo. Lo scontrino è ancora piegato nel tuo canovaccio.",
 "P2": "Non hai provato il PIN. Hai letto le schede dei quattro reperti sul tavolo (testi nel tuo `telefono.md`).",
}
ZONE = """**Intorno alla stufa del salotto** (mai dentro o sopra): cesto di vimini della legna con l'attizzatoio, tappeto davanti alla stufa (anche sotto il bordo), mensola sopra la stufa (non si tocca: è calda), e lì vicino il grosso vaso nell'angolo (dietro c'è già il foglio «Atto 3» visto da tutti), il vasetto di rame sul davanzale.
**Zona notte (primo piano)**: corridoio con armadio a muro e cassettiera; camera grande matrimoniale, camera con letto a castello, cameretta singola (letti, materassi, comodini, armadi, sedie; valigie e borse fuori gioco); bagno di sopra (mobiletto, cesto della biancheria, mensola). Nell'Atto 2 sono già stati controllati: armadio del corridoio, mobiletto e cesto del bagno."""

for pk in P:
    pv = PRIV.get(pk, [])
    priv = "\n".join(f"- Da **{a}** ({how}):\n  {txt}" for a, how, txt in pv) if pv else "- Nessun messaggio privato per te."
    ex = f"\n\n**Cosa noti:** {EXTRA[pk]}" if pk in EXTRA else ""
    own = f"\n- {OWN[pk]}" if pk in OWN else ""
    body = f"""
## Esito del round 13
**Messaggi privati ricevuti:**
{priv}{ex}

**Il telefono di Ludo** è stato sbloccato (PIN 301216) da P1, P3, P4, P5 e P6; P3 l'ha letto ad alta voce. Il testo è nel tuo `telefono.md` e in `trascrizione.md`. Le schede dei reperti che hai letto tu sono nel tuo `telefono.md`.

## Cosa succede adesso: PERQUISIZIONE dell'Atto 3 (22:40 circa)
Zone: **zona notte, di nuovo, e intorno alla stufa del salotto**. **2 fogli da trovare.** Timer: **7 minuti**. Quello che si trova va sul tavolo **prima delle arringhe**.

{ZONE}

Regole:
- Chi ha nascosto un oggetto non lo cerca.{own}
- Adesso i fogli «Atto 3» si possono aprire: chi li trova li legge per primo e può tenerli fino alle arringhe.
- Se dopo 7 minuti un foglio non è stato trovato, chi l'ha nascosto guida con «acqua, fuochino, fuoco».
- «Prendere un reperto dal tavolo» vale anche durante la perquisizione: chi resta in cucina lo dichiari.

## Cosa scrivere in `round/14-{pk}.md`
- `## AZIONI`: **obbligatorio**. Dove sei durante i 7 minuti. Se cerchi: fino a **5 punti precisi**, in ordine. Se resti in cucina o di guardia o tenti di prendere qualcosa, descrivi come. Cosa fai se trovi qualcosa.
- `## AD ALTA VOCE`: battute, risposte (facoltativo). `## PRIVATO A Px` e `## DIARIO` come sempre.
- Prossimo round (15): esame dei fogli, discussione, **verbale dell'Atto 3**. Poi round 16: **arringhe** e **voto**.
"""
    write_turno(pk, "14", "Atto 3, perquisizione", body)
print("ok")
