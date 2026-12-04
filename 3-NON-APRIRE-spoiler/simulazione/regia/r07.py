# -*- coding: utf-8 -*-
from comune import *
trascr(open(os.path.join(HERE, "tmp_append.md"), encoding="utf-8").read())
trascr("""
---
### Perquisizione dell'Atto 1 — cucina e ingresso (21:15 circa)

*Piatti nel lavello. Qualcuno fa partire il timer dell'app: 7 minuti. Si cerca in cucina e nell'ingresso.*
""")

PRIV = {
 "P1": [("P5 (Dani)", "prendendo la penna dal tavolo, a bassa voce", "«Alex. Affare. Ma il patto è: la porchetta, il salame, i salumi in generale non esistono più per te stasera. Né a voce, né a gesti, né alzando le sopracciglia quando passa il vassoio. E se qualcun altro ci prova, tu cambi discorso. Firmo adesso, davanti a tutti, così vedi che sono di parola. E lo sponsor vegano lo voglio per iscritto, eh.» (Subito dopo P5 ha firmato la riga «Firma 2».)")],
 "P2": [("P3 (Vale)", "sottovoce, quando le passi accanto con i piatti", "«Sasha, ci ho pensato. Alex era con me tutto il tempo, lo giuro. Quindi Alex il ferro da stiro non l'ha preso. Tu invece eri in bagno al piano di sotto nei cinque minuti sbagliati. Se c'è qualcosa che non hai detto, dillo adesso, perché il palo santo ti frega.»")],
 "P3": [("P1 (Alex)", "sottovoce, passandoti il parmigiano", "«Chi ha creato il wallet secondo me è Gabri, ma non ne sono sicuro, davvero. L'appuntamento delle 18:45 non era mio, ero con te, lo sai. E occhio: Gabri racconta la storia del video ubriaco, ma noi due sappiamo cosa c'era nella cartellina. Non era un video. Se a un certo punto ci serve, lo tiriamo fuori insieme, ma per ora zitti sulla camera. D'accordo? Ah, e tu cos'era la \"cosa\" che dovevi recuperare? Tanto io la mia riga sulla scaletta l'ho vista, e anche la tua.»")],
 "P4": [("P3 (Vale)", "sottovoce, mentre ti toglie il piatto", "«Fede. Sì, Ludo aveva roba anche su di me. Una cavolata di lavoro, roba di pasticceria, non c'entra niente con soldi o con la cantina, e non te la dico. E la nonna non è Pina, tranquillo, nonna Pina non c'entra. Però hai ragione su una cosa: l'appuntamento delle 18:45 non era mio, e non era di Alex, perché eravamo su. Secondo te di chi era?»")],
 "P5": [("P6 (Gabri)", "passandoti il parmigiano, sottovoce", "«Hai visto, il blackout l'ho detto io, così siamo a posto con la cucina. Però, Dani... perché hai detto \"la lettera nella capsula\"? Come fai a sapere che la mia lettera c'entra? Tu l'hai letta, la mia lettera? Dimmelo dritto, tanto rimane qui.»")],
 "P6": [("P2 (Sasha)", "si avvicina mentre si sparecchia, sottovoce", "«Gabri. Ti stanno massacrando con la ring light e col video, e io ti ci ho messo in mezzo, ok, scusa. Facciamo pace: io smetto. Ma tu sei onesto, e l'hai detto tu: avevi la torcia puntata per terra, andavi di fretta. Non puoi giurare che il tappeto fosse vuoto, puoi solo dire che non mi hai vista. Dillo così, come l'hai detto la prima volta. E al verbale guardiamo Dani: è l'unico che ha ammesso di essere salito per la scala. Io sono con te.»"),
        ("P5 (Dani)", "piano, mentre vi passate l'acqua", "«Gabri, ti dico la verità perché te la meriti: non mi ricordo niente di preciso. Era un'impressione, tiravo a indovinare, la canzone mi sembrava \"vecchia\". Però hai reagito come uno che ha un'altra cosa, oltre al video. Il video l'hai detto a tutti, bravo, coraggioso. Ma c'è altro, vero? Io il patto lo tengo. Se vuoi dirmelo, sono una tomba. Letteralmente, con quello che c'è in cantina.»")],
}
OWN = {
 "P1": "Tu hai nascosto **D1** in cucina (pensile alto sopra la credenza, dietro il barattolo delle tisane): quel punto non lo controlli e non lo indichi.",
 "P4": "Tu hai nascosto **D2** in cucina (credenza bassa, sotto il centrino grande): quel punto non lo controlli e non lo indichi.",
 "P5": "Tu hai nascosto **O1** nell'ingresso (stivale di gomma alto destro, scarpiera): quel punto non lo controlli e non lo indichi.",
}
EXTRA = {
 "P1": "La lettera d'intenti ora ha due firme: Vale Bonetti (Firma 1) e Dani Ferrante (Firma 2).",
 "P2": "",
 "P3": "Sparecchiando sei passata davanti alla cassettiera e alla dispensa: ante e cassetti chiusi, a occhio non si vede niente di strano.",
 "P4": "",
 "P5": "",
 "P6": "",
}
ZONE = """**Cucina**: frigorifero (staccato di qualche centimetro dal muro), pensili alti con barattoli (caffè, zucchero, tisane), dispensa a muro con due ante (pasta, scatolame, farina), credenza bassa con centrini e fruttiera, cassettiera a quattro cassetti (posate, canovacci, tovaglie, uno quasi vuoto con elastici e candele), cestino della differenziata sotto il lavello, tavolo da pranzo e sedie. Piano cottura e forno sono in uso.
**Ingresso**: attaccapanni con sei-sette giacche e giacconi (tasche comprese; dietro, lo sportello del quadro elettrico), scarpiera a tre ripiani con scarponi, doposci e un paio di stivali di gomma alti, panca di legno, cesto di vimini con sciarpe, cappelli e guanti, mobiletto basso con due cassetti, portaombrelli. La porta della cantina (scena del crimine) resta chiusa."""

for pk in P:
    pv = PRIV[pk]
    priv = "\n".join(f"- Da **{a}** ({how}):\n  {txt}" for a, how, txt in pv) if pv else "- Nessun messaggio privato per te."
    ex = f"\n\n**Cosa noti:** {EXTRA[pk]}" if EXTRA[pk] else ""
    own = f"\n- {OWN[pk]}" if pk in OWN else ""
    body = f"""
## Esito del round 06
**Messaggi privati ricevuti (fine del primo):**
{priv}{ex}

Il dialogo completo è in `trascrizione.md`.

## Cosa succede adesso: PERQUISIZIONE (21:15 circa, tra il primo e il secondo)
Zone dell'Atto 1: **cucina e ingresso**. Ci sono **3 cose da trovare**. Timer: **7 minuti**.

{ZONE}

Regole che valgono adesso (dalle Regole dell'app):
- Chi ha nascosto un oggetto non lo cerca.{own}
- Chi trova qualcosa lo esamina per primo e può tenerlo per sé fino all'arrivo della portata successiva (il secondo); poi va sul tavolo.
- Oggetto con cartellino: chi lo trova inserisce il codice nella sezione Reperti dell'app. Foglio piegato: si apre solo dall'atto scritto sull'etichetta. Un oggetto di un atto successivo si rimette dov'era, chiuso.
- Se dopo 7 minuti un oggetto non è stato trovato, chi l'ha nascosto guida la ricerca con «acqua, fuochino, fuoco».

## Cosa scrivere in `round/07-{pk}.md`
- `## AZIONI`: **obbligatorio**. Elenca **in ordine** i punti che controlli in 7 minuti, **massimo 5**, precisi (stanza + mobile + dove: per esempio «ingresso, cesto di vimini, sotto i guanti»). Scrivi anche cosa fai se trovi qualcosa (lo esamini subito? lo annunci? lo tieni in tasca fino al secondo?). Puoi anche dichiarare di tenere d'occhio qualcuno o qualcosa.
- `## AD ALTA VOCE`: battute durante la ricerca (facoltativo).
- `## PRIVATO A Px` e `## DIARIO` come sempre.
L'arbitro risolve chi trova cosa e te lo comunica nel prossimo turno. Il **verbale dell'Atto 1** si fa nel round 08, dopo l'esame dei ritrovamenti.
"""
    write_turno(pk, "07", "Atto 1, perquisizione di cucina e ingresso", body)
print("ok")
