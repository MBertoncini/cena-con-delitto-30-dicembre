# -*- coding: utf-8 -*-
from comune import *
trascr(open(os.path.join(HERE, "tmp_append.md"), encoding="utf-8").read())

LETTERA = """Foglietto stampato aperto da P1 sul tavolo:
> **BAITLY S.R.L. · LETTERA D'INTENTI**
> Le persone che firmano dichiarano il proprio interesse a investire in Baitly, l'app che prenota i rifugi con l'intelligenza artificiale, alle condizioni che verranno presentate il 7 gennaio 2027.
> Firma 1: ______ · Firma 2: ______ · Firma 3: ______"""
tel_all("[Tavolo] La lettera d'intenti di Baitly (mostrata da P1 durante l'aperitivo)", LETTERA, only=["P2", "P3", "P4", "P5", "P6"])

PRIV = {
 "P1": [("P3 (Vale)", "sussurro, mentre prende un'altra tartina accanto a te", "«Alex. Ok, noi due sappiamo dov'eravamo. Io non dico niente della camera, tu non dici niente della camera. Eravamo \"di sopra\", punto. Se qualcuno ci chiede proprio dritto \"eravate insieme?\" vediamo, ma intanto zitti. E la foto mossa della scaletta… si legge qualcosa? Io ho letto solo le prime tre righe prima che mi cadesse la torcia. Dimmi se c'è altro dopo \"Dani\".»")],
 "P2": [],
 "P3": [("P1 (Alex)", "sussurro, mentre prendete da bere vicino alla credenza", "«Vale. Noi due eravamo insieme di sopra, lo sappiamo. Io la camera di Ludo non la nomino, se non la nomini tu. Se qualcuno ce lo chiede diretto \"eravate insieme?\", diciamo di sì, eravamo nel corridoio delle camere, ognuno a cercare roba sua. Punto. Siamo l'uno l'alibi dell'altra, ci conviene tenerlo pulito. Ah, e firmami 'sta lettera d'intenti, che mi serve. Ci vuole un secondo.»"),
        ("P2 (Sasha)", "si avvicina mentre prendi un'oliva, sottovoce", "«Vale, senti. Tu ed io siamo le uniche due con una versione che si incastra: tu mi hai vista, io sono stata lì. Siamo pulite tutte e due. Al verbale, Fede: è stato da solo a due passi dalla cantina per un quarto d'ora, ha litigato con Ludo, e adesso ci fa il misterioso con \"ho sentito una cosa\". Mi stai dietro? Puntiamo lui al tre e chiudiamo il Prologo.»")],
 "P4": [("P1 (Alex)", "a bassa voce, mentre sei vicino al frigo", "«Fede, sedici minuti al buio davanti alla porta della cantina col telefono morto alle 18:55. Ti credo, eh. Ma se hai sentito qualcosa — passi, la porta che cigola, la scala — dimmelo a me prima che lo dica davanti a tutti, così ti aiuto a capire da dove veniva. Io ero di sopra, dalle scale si sente tutto ma dall'ingresso no. E dimmi una cosa: tu dalle 15 alle 18:30 dov'eri? Sei l'unico che \"conosce la baita\", e il quadro l'hai trovato al primo colpo al buio.»")],
 "P5": [("P4 (Fede)", "sottovoce, vicino al tavolo dei salumi", "«Dani, tu dalla cucina mi sentivi bestemmiare. Verso le sette meno due mi hai sentito dire \"Ludo? Sei tu? Fammi luce\"? Se sì, dillo al tavolo quando te lo chiedono, perché mi copre. E chi ti è venuto addosso: veniva dall'ingresso o dal salotto? Alto, basso? Odore di qualcosa?»"),
        ("P6 (Gabri)", "a voce bassissima, mentre riempi il bicchiere", "«Dani. Quello che ti è venuto addosso in cucina al buio ero io. Verso le sette meno sette. Tu stavi masticando e... sapevi di affumicato. Non di \"cose sane\". Io non l'ho detto a nessuno e non lo dico, se nessuno me lo chiede dritto. Però tu non mi metti in mezzo, ok? Io ero lì un minuto, poi sono tornato su. Pari.»")],
 "P6": [("P5 (Dani)", "ti prende per il gomito e ti porta vicino al frigo, sussurrando", "«Gabri, alle sette meno sette, in cucina, al buio, qualcuno mi è venuto addosso con un cerchio grosso e rigido in mano e mi ha detto \"scusa\". Profumava di vaniglia. Eri tu, vero? Tranquillo, non ho detto il nome a nessuno. Per ora. Però dimmi la verità su una cosa: cosa ci facevi giù in cucina, e cosa c'è che non vuoi che si sappia di te? Tu mi dai una cosa vera, io tengo la bocca chiusa sulla ring light. Affare?»")],
}
ASKED = {
 "P1": "P5: cos'è il pezzetto che hai ritagliato e messo nella cover? · P2: «Perché, tu non te lo ricordi [chi creò il portafoglio]?» · P6: «Perché proprio il portafoglio? Tu te lo ricordi chi l'ha creato?» · P4: «Hai visto qualcuno salire le scale verso le sette? Una luce, un'ombra?»",
 "P2": "P1: «Dani ti è passato davanti, sì o no?» · P3: le cuffie andavano offline col Wi-Fi saltato? · P5: «Non hai sentito NIENTE?» · P4: «Alle 18:58 è passato qualcuno in salotto? Sì o no?» · P6 ha detto che verso le 18:50 il salotto gli è sembrato vuoto.",
 "P3": "P4: «Che roba cercavi di sopra?» · P1: firmare la lettera d'intenti.",
 "P4": "P2: «Di cosa parlavate tu e Ludo dietro la legnaia?» · P3: «Paghi cosa, Fede? E che c'entra la mamma di Ludo?» (P3 ha riferito a tutti la frase sentita alle 16:30).",
 "P5": "P1, P2, P3, P4: chi ti è venuto addosso in cucina, a che ora, com'era? · P3: «un tempio con dentro una porchetta?»",
 "P6": "P1: «Ti chiedo diretto: chi hai visto quando sei sceso?» · P1, P2, P4: la ring light era attaccata alla corrente quando è saltato tutto? · P3: perché non ci vedevi niente, con la torcia del telefono? · P4: a che ora sei sceso e fin dove sei arrivato? · P5: «Quando l'hai scritta, Neve a dicembre?» · P1: firmare la lettera d'intenti.",
}
OBS = {
 "P1": "La lettera d'intenti è aperta sul tavolo con la penna sopra; per ora nessuno l'ha firmata.",
 "P2": "Le sei penne sul tavolo sono tutte a inchiostro blu. Dal punto in cui sei vedi il tavolo, la porta verso il salotto e la stufa.",
 "P3": "Hai offerto di nuovo il salame a P5, che l'ha rifiutato e ha preso olive e grissini.",
 "P4": "Mentre parlavi guardavi in faccia P2 e P6: entrambi ti ascoltano con attenzione; niente che tu possa leggere con certezza.",
 "P5": "Sei appoggiato al frigo. Nessuno si è seduto sul divano del salotto: siete tutti in piedi in cucina.",
 "P6": "Dal vassoio: P5 ha rifiutato il salame due volte (una offerta da P3) e mangia solo olive e grissini; P4 ha preso il salame.",
}

for pk in P:
    pv = PRIV[pk]
    if pv:
        priv = "\n".join(f"- Da **{a}** ({how}):\n  {txt}" for a, how, txt in pv)
    else:
        priv = "- Nessun messaggio privato per te."
    body = f"""
## Esito del round 03
**Messaggi privati ricevuti:**
{priv}

**Domande rivolte direttamente a te al tavolo** (tutto il dialogo è in `trascrizione.md`): {ASKED[pk]}

**Cosa noti:** {OBS[pk]}

## Cosa succede adesso (circa 20:35, fine dell'aperitivo)
Ultimo giro di domande, poi si chiude il Prologo con il **verbale** (punto 5 di «Adesso»: «Prima del primo: verbale»). Dopo arriva il primo e si apre la busta dell'Atto 1.
- `## AD ALTA VOCE`: risposte e ultime domande.
- `## PRIVATO A Px`: se vuoi.
- `## AZIONI`: **obbligatorio** scrivere una riga `VERBALE: indico Px` (al tre ognuno indica con il dito la persona che sospetta di più; il nome più indicato va a verbale, con il motivo in una riga; in caso di pareggio, tutti i nomi a pari merito). Puoi aggiungere il motivo che proporresti. Altre azioni facoltative (per esempio firmare la lettera d'intenti sul tavolo).
- Ultima occasione per gli obblighi «DEVI» del Prologo.
"""
    write_turno(pk, "04", "Prologo, fine aperitivo e verbale", body)
print("ok")
