# -*- coding: utf-8 -*-
import os, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import strumenti as S
C = S.C
SIM = os.path.dirname(HERE)

P = {"P1": "alex", "P2": "sasha", "P3": "vale", "P4": "fede", "P5": "dani", "P6": "gabri"}
SHORT = {k: C.NAMES[v].split()[0] for k, v in P.items()}
HIDE_ORDER = ["P2", "P3", "P5", "P6", "P4", "P1"]
casa = open(os.path.join(HERE, "casa.md"), encoding="utf-8").read()

ITEMS = {
 "alex": [("D1", "un foglio piegato in tre, " + S.LABELS["D1"]), ("D6", "un foglio piegato in tre, " + S.LABELS["D6"])],
 "dani": [("O1", "una vecchia ciabatta multipresa (prolunga elettrica a quattro prese, scollegata), con " + S.tag("O1")), ("D5", "un foglio piegato in tre, " + S.LABELS["D5"])],
 "gabri": [("O4", "una vaschetta di plastica vuota da affettato, lavata e asciutta, con " + S.tag("O4"))],
 "sasha": [("O3", "un mazzo di tre vecchie chiavi su un anello con un portachiavi di plastica, con " + S.tag("O3"))],
 "vale": [("O2", "una scatola di latta da biscotti vuota con coperchio, con " + S.tag("O2") + " Dentro ci sono due fogli piegati: " + S.LABELS["D3"] + "; " + S.LABELS["D4"])],
 "fede": [("D2", "un foglio piegato in tre, " + S.LABELS["D2"])],
}

BADGES = ", ".join(f"{k} **{SHORT[k].upper()}**" for k in P)

def telefono(pk):
    c = P[pk]
    items = "\n".join(f"- **{code}**: {desc}" for code, desc in ITEMS[c])
    return f"""# Telefono e documenti di {pk} ({C.NAMES[c]})

File cumulativo: tutto quello che hai ricevuto finora (app, fogli, documenti in mano o visti). Le sezioni nuove si aggiungono in fondo.

---
## [Carta] Il foglio PERSONAGGIO (pescato all'estrazione, ce l'hai in tasca)

{S.get('sheet_' + c)}

---
## [App] Schermata iniziale

«Neve Rossa — Un delitto in baita, 30 dicembre 2026». *Il tuo personaggio — Inserisci il codice che trovi nella tua busta* [campo] [Entra]. Pulsanti: «Regole», «Scaletta della serata». In basso: «Funziona senza internet. Nessun dato esce dal telefono.»

Hai inserito il codice. Ora l'app mostra:
- In alto: **{C.NAMES[c]}** — *{C.TAGLINES[c]}*
- Pulsante **La mia scheda**
- **Capitoli** — «Ogni capitolo si apre con la parola d'ordine che trovate nella sua busta.»: Prologo (all'aperitivo) 🔒 · Atto 1 (quando arriva il primo) 🔒 · Atto 2 (quando arriva il secondo) 🔒 · Atto 3 (quando arriva il dolce) 🔒 · Rivelazione (solo dopo il voto) 🔒. Ogni capitolo, una volta aperto, ha due pulsanti: «Ad alta voce» e «Solo per me».
- **Reperti (oggetti con cartellino)** — «Hai trovato un oggetto con un cartellino? Inserisci qui il codice scritto sul cartellino. Lo leggi tu per primo; poi, entro l'arrivo della portata successiva, l'oggetto va messo sul tavolo.»
- **Timer perquisizione** (7 min / 1 min / Stop) — «7 minuti per la perquisizione, 1 minuto per le arringhe.»
- **Taccuino** — «Appunti privati. Restano su questo telefono.»
- **Regole** · **A−** · **Ricomincia o cambia personaggio**

---
## [App] Regole

{S.get('rules')}

---
## [App] Scaletta della serata

{S.get('howto')}

---
## [App] La mia scheda ({C.NAMES[c]})

{S.get('base_' + c)}

---
## [Oggetti] Cosa hai preso dal sacchetto per nasconderlo

{items}

---
{casa}
---
## [Tavolo] Materiale di gioco visibile a tutti

{S.get('materiale')}
"""

def turno(pk):
    c = P[pk]
    pos = HIDE_ORDER.index(pk) + 1
    codes = " e ".join(code for code, _ in ITEMS[c])
    return f"""# Turno di {pk} — Round 01: arrivo, estrazione, nascondigli

**Il tuo personaggio: {C.NAMES[c]}** (badge «{SHORT[pk].upper()}»). Gli altri ti conoscono come {pk}.

## Cosa succede adesso
- 30 dicembre 2026, 19:30. Siete arrivati in baita (la casa è descritta nel tuo `telefono.md`). Fuori neve alta.
- P4 ha letto ad alta voce le **Regole** dall'app (il testo è nel tuo `telefono.md` e in `trascrizione.md`).
- **Estrazione**: c'erano sei buste identiche mescolate. Ne hai pescata una, ti sei appartato, hai aperto il foglio PERSONAGGIO e hai inserito il codice nell'app. L'app ha accettato il codice e ti mostra «La mia scheda». Tutto è nel tuo `telefono.md`: leggilo per intero.
- Ognuno ha ritagliato e appuntato il badge. Badge visibili a tutti: {BADGES}.
- **Nascondigli**: a turno, due minuti a testa, con gli altri in un'altra stanza. Ordine estratto: {' → '.join(HIDE_ORDER)}. Tu sei il n. {pos}. Quando tocca a te prendi dal sacchetto **{codes}** (descrizione nel `telefono.md`) e li nascondi seguendo la tua scheda. Nessuno ti vede.
- Le buste dei capitoli sono chiuse al centro del tavolo. La prossima a essere aperta è quella del **Prologo**, all'aperitivo, quando tutti avranno nascosto le proprie cose.

## Cosa scrivere in `round/01-{pk}.md`
- `## AZIONI`: **obbligatorio**. Per ogni cosa da nascondere scrivi il punto esatto della casa (stanza + mobile + dove, per esempio «cucina, dispensa a muro, anta sinistra, ripiano in basso, dietro i pacchi di pasta»), rispettando la zona e le regole della tua scheda. Puoi anche dire cosa indossi (vedi «Cosa indossare»).
- `## AD ALTA VOCE`: facoltativo. Chiacchiere mentre aspettate il vostro turno per nascondere. Nessuno ha ancora aperto il Prologo: non sapete nulla del delitto.
- `## PRIVATO A Px`: facoltativo.
- `## DIARIO`: le tue impressioni su regole, scheda e preparazione (non viene letto da nessuno al tavolo).

Ricorda: leggi solo la tua cartella e `trascrizione.md`. Non mostrare il foglio personaggio né lo schermo.
"""

for pk in P:
    d = os.path.join(SIM, "giocatori", pk)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "telefono.md"), "w", encoding="utf-8").write(telefono(pk))
    open(os.path.join(d, "turno.md"), "w", encoding="utf-8").write(turno(pk))
os.makedirs(os.path.join(SIM, "round"), exist_ok=True)

tr = f"""# Neve Rossa — trascrizione pubblica della serata

*Baita, 30 dicembre 2026. Sei giocatori al tavolo: P1, P2, P3, P4, P5, P6. Qui c'è solo quello che si dice ad alta voce e quello che tutti possono vedere.*

---
## Arrivo (19:30)

*Si arriva, si tolgono gli scarponi, si sistemano i giacconi sull'attaccapanni dell'ingresso. Sul tavolo della cucina: sei buste bianche identiche, cinque buste con etichetta (PROLOGO, ATTO 1, ATTO 2, ATTO 3, FINALE), un sacchetto di stoffa chiuso, sei schede di voto, il foglio «Verbale per i carabinieri / Tabellone dei punti», sei penne, una ciotola, nastro adesivo, forbici, spille da balia.*

*P4 apre l'app sul telefono, tocca «Regole» e legge ad alta voce:*

{S.get('rules')}

---
## Estrazione (19:40)

*Le sei buste identiche vengono mescolate. Ognuno ne pesca una, si apparta in un angolo diverso della casa, apre il foglio e scrive il codice nell'app. Uno alla volta tornano al tavolo, ritagliano il badge e lo appuntano con una spilla.*

*Badge: {BADGES}.*

---
## Nascondigli (19:50)

*Ordine estratto: {' → '.join(HIDE_ORDER)}. A turno ognuno prende dal sacchetto le proprie cose e ha due minuti per nasconderle, mentre gli altri aspettano in un'altra stanza con la porta chiusa.*
"""
open(os.path.join(SIM, "trascrizione.md"), "w", encoding="utf-8").write(tr)
print("ok")
