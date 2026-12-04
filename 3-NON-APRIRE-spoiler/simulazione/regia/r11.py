# -*- coding: utf-8 -*-
from comune import *
trascr(open(os.path.join(HERE, "tmp_append.md"), encoding="utf-8").read())
trascr("""
---
### Perquisizione dell'Atto 2 — salotto e zona notte (22:00 circa)

*Il timer riparte: 7 minuti. Si cerca in salotto e al piano di sopra (spazi comuni, niente valigie).*
""")
tel_append("P1", "[Tavolo] Campioni di scrittura (aggiornamento)", "Un terzo tovagliolo di P5: «NAMASTÉ» in stampatello storto, a matita. P2 ha rifiutato di scrivere il campione.")
for pk in ["P2", "P3", "P4", "P5", "P6"]:
    tel_append(pk, "[Tavolo] Campioni di scrittura (aggiornamento)", "Un terzo tovagliolo di P5: «NAMASTÉ» in stampatello storto, a matita. P2 ha rifiutato di scrivere il campione.")

PRIV = {
 "P1": [("P2 (Sasha)", "sottovoce, mentre sparecchiate il secondo", "«Alex. Tu vuoi sapere chi ha svuotato il Fondo, no? Non io: io ho scritto le parole davanti a sette persone e poi Ludo ha chiuso la busta e l'ha murata. Chi ha avuto la capsula a disposizione per dieci anni, con le chiavi in tasca e i debiti, è Fede. E \"ultima possibilità\" è una frase da creditore. Pensaci prima del verbale. La firma sulla tua lettera resta in piedi, comunque: tirala fuori e te la faccio.»"),
        ("P3 (Vale)", "sottovoce, passandoti il pane", "«Grazie, davvero. Ora siamo blindati. Se ti chiedono \"cosa avete trovato\" dì il vero, la cartellina e la lettera di Gabri: ormai Gabri ha confessato la ciabatta e il video, la lettera è roba sua, se esce esce. Io comunque voto Sasha.»")],
 "P2": [("P1 (Alex)", "sottovoce, quando gli ripassi il pane", "«No, Sasha. E l'ho detto a tutti, scusa ma non mi piacciono i baratti con i voti. Se non sei stata tu, dimmi una cosa vera: alle 18:45 dov'eri davvero? Perché dalle 18:40 \"sul tappeto\" non regge, e lo sai.»")],
 "P4": [("P3 (Vale)", "sottovoce, quando le passi vicino", "«Fede, siamo pari per la legnaia, ok. Ma tu la stufa la carichi: puoi guardare se dentro c'è ancora un pezzo di busta verde? Se c'è, è chiusa.»")],
 "P5": [("P6 (Gabri)", "mentre si sparecchiano i piatti del secondo", "«Dani, grazie per aver confermato le 53. Una cosa: quando hai trovato Ludo alle 19:40, la porta della cantina era aperta o chiusa? Il ferro da stiro la teneva aperta, no? Se era chiusa, qualcuno ha spostato il ferro prima.»")],
 "P6": [("P5 (Dani)", "piano, mentre gli passi il piatto", "«Grazie, Gabri. Non ti chiedo cosa c'è scritto. Solo una cosa, sì o no, poi giuro che smetto: c'entra la canzone? Se mi dici di no, ti credo e chiudiamo qui. Il patto regge da parte mia, sempre.»")],
}
ASK = {
 "P1": "P6: «Tu cercavi le parole per usarle o per vedere se qualcun altro poteva controllare il saldo?» e, a te e a P3: «In camera di Ludo avete trovato delle lettere?»",
 "P2": "P4: «Quante persone hai sentito passare? Una o due? Dal lato dell'ingresso o della cucina?» e «Hai messo dentro qualcosa [nella stufa], sì o no?». P1: «Con cosa l'hai aperto lo studio?» P6 e P5: «Cosa hai bruciato?»",
 "P3": "P6, a te e a P1: «In camera di Ludo avete trovato delle lettere?» P5: «E stasera il dolce?»",
 "P4": "P2: «In questi dieci anni, con le chiavi, sei mai sceso in cantina? Sì o no?»",
 "P5": "P4: «Alle sette, dalla cucina alla scala, hai sentito o visto qualcuno in salotto?»",
 "P6": "Nessuna nuova domanda diretta a te.",
}
OWN = {
 "P1": "Tu hai nascosto **D6** in salotto (dietro il grosso vaso di ceramica nell'angolo): non lo cerchi e non lo indichi.",
 "P2": "Tu hai nascosto **O3** al piano di sopra (bagno, mobiletto, cassetto in basso): non lo cerchi e non lo indichi.",
 "P3": "Tu hai nascosto **O2** in salotto (cesta dei plaid): non lo cerchi e non lo indichi.",
 "P5": "Tu hai nascosto **D5** al piano di sopra (camera col letto a castello, sotto il materasso di sotto): non lo cerchi e non lo indichi.",
 "P6": "Tu hai nascosto **O4** in salotto (poltrona vicino alla libreria, sotto il cuscino): non lo cerchi e non lo indichi.",
}
ZONE = """**Salotto**: stufa a legna con sportello a vetro (ancora calda: non si tocca), tappeto davanti alla stufa, cesto di vimini della legna con l'attizzatoio accanto alla stufa, divano a tre posti con quattro cuscini, due poltrone con il loro cuscino (una vicino alla libreria, una vicino alla finestra), libreria a muro (libri, giochi da tavolo, soprammobili), cesta con plaid e coperte (accanto alla libreria), tende pesanti alle due finestre, grosso vaso di ceramica a terra nell'angolo, vasetto di rame sul davanzale, tavolino basso. Il cuscino da meditazione non c'è: nella casa vera non esiste.
**Zona notte (primo piano)**: corridoio con armadio a muro (vecchie giacche invernali, mensola alta con scatole) e cassettiera bassa con centrino e lampada; camera grande matrimoniale, camera con letto a castello, cameretta singola (letti, comodini con cassetto, armadi, sedie con vestiti; valigie e borse fuori gioco); bagno di sopra (mobiletto con tre cassetti, cesto della biancheria, mensola sopra il lavandino)."""

for pk in P:
    pv = PRIV.get(pk, [])
    priv = "\n".join(f"- Da **{a}** ({how}):\n  {txt}" for a, how, txt in pv) if pv else "- Nessun messaggio privato per te."
    own = f"\n- {OWN[pk]}" if pk in OWN else ""
    body = f"""
## Esito del round 10
**Messaggi privati ricevuti:**
{priv}

**Domande rimaste rivolte a te:** {ASK[pk]}

Il dialogo completo è in `trascrizione.md`.

## Cosa succede adesso: PERQUISIZIONE dell'Atto 2 (22:00 circa)
Zone: **salotto e zona notte** (solo spazi comuni, niente valigie). **3 cose da trovare.** Timer: **7 minuti**. La cucina (con il tavolo e i reperti O1, D1, D2) non è zona di perquisizione.

{ZONE}

Regole che valgono adesso:
- Chi ha nascosto un oggetto non lo cerca.{own}
- In zona notte potreste trovare un foglio con l'etichetta «Atto 3»: si rimette dov'era senza aprirlo (vale per ogni oggetto di un atto successivo).
- Chi trova qualcosa lo esamina per primo; può tenerlo fino all'arrivo del dolce, poi va sul tavolo. Oggetto con cartellino: codice nella sezione Reperti dell'app. Fogli: si aprono solo se l'etichetta dice l'atto in corso (o uno precedente).
- Se dopo 7 minuti un oggetto non è stato trovato, chi l'ha nascosto guida con «acqua, fuochino, fuoco».
- «Prendere un reperto dal tavolo»: vale anche durante la perquisizione. Chi resta in cucina o fa la guardia lo dichiari.

## Cosa scrivere in `round/11-{pk}.md`
- `## AZIONI`: **obbligatorio**. Dove sei durante i 7 minuti. Se cerchi: elenca **in ordine** fino a **5 punti precisi** (stanza + mobile + dove). Se resti in cucina, di guardia o fai altro, scrivilo con precisione (cosa fai, cosa guardi, se tenti di prendere qualcosa e come). Scrivi anche cosa fai se trovi qualcosa.
- `## AD ALTA VOCE`: battute durante la ricerca, risposte alle domande (facoltativo).
- `## PRIVATO A Px` e `## DIARIO` come sempre.
"""
    write_turno(pk, "11", "Atto 2, perquisizione di salotto e zona notte", body)
print("ok")
