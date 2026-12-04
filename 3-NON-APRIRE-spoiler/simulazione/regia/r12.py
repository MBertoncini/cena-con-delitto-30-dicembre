# -*- coding: utf-8 -*-
from comune import *
trascr(open(os.path.join(HERE, "tmp_append.md"), encoding="utf-8").read())
trascr("*Si torna in cucina. Sul tavolo ci sono la ciabatta (O1), il biglietto (D1), i tovaglioli-campione e la scatola di latta chiusa (O2). Lo scontrino (D2) non c'è più. P3 sta impiattando il dolce, con il canovaccio sulla spalla.*")

tel_append("P1", "[Trovato da te] Reperto O4 (salotto, poltrona vicino alla libreria, sotto il cuscino)", "Una vaschetta di plastica vuota da affettato con " + S.tag("O4") + "\nHai inserito ERMELLINO nella sezione Reperti. L'app mostra:\n\n" + S.get("rep_O4") + "\n\n(L'oggetto fisico è una vaschetta qualunque, pulita: il testo dell'app descrive com'è nella storia.) Ce l'hai tu.")
tel_append("P6", "[Trovato da te] Reperto O2 (salotto, cesta dei plaid, in fondo sotto il primo plaid)", "Una scatola di latta da biscotti con coperchio e " + S.tag("O2") + "\nNon l'hai aperta e non hai ancora inserito il codice: l'hai posata chiusa sul tavolo della cucina. Dentro, a giudicare dal peso e dal rumore, ci sono dei fogli.")
d6 = "Dietro il grosso vaso di ceramica nell'angolo del salotto, attaccato con il nastro sul lato verso il muro: " + S.LABELS["D6"] + ". Rimesso dov'era, chiuso (P4 l'ha trovato per primo e l'ha annunciato)."
for pk in ["P2", "P4", "P5", "P6"]:
    tel_append(pk, "[Visto] Un foglio «Atto 3» dietro il vaso del salotto", d6)
tel_append("P3", "[Azione riuscita] Lo scontrino D2", "Durante la perquisizione, rimasta sola in cucina (dopo che P6 era passato a posare la scatola di latta ed era tornato in salotto), hai «pulito il tavolo» con il canovaccio raccogliendo lo scontrino D2. Ora è piegato nel canovaccio, sulla tua spalla. **Nessuno ti ha vista.** Sul tavolo hai sistemato i piatti da dolce dove c'era lo scontrino.")

PRIV = {
 "P1": [("P3 (Vale)", "sottovoce, prima che partisse il timer", "«Scusa, Gabri me l'ha chiesto dritto delle lettere, dovevo dire di sì. Non ho detto cosa c'era scritto. Ho detto della scaletta perché tanto il mio scontrino è già sul tavolo e la tua riga è solo \"ALEX…\". Il porchetta-gate di Dani l'ho buttato lì per vedere come reagisce. Vai in salotto, la capsula secondo me è lì.»")],
 "P3": [("P4 (Fede)", "sottovoce, passando dalla cucina", "«Al dolce la apro davanti a tutti, non adesso: se ci metto le mani da solo, poi Sasha dice che il pezzo verde ce l'ho messo io. Tu tieni gli occhi sul tavolo, che io li tengo sulla stufa.»")],
 "P5": [("P6 (Gabri)", "passandoti l'ultimo piatto, senza guardarti", "«No, Dani. Non c'entra la canzone. Chiudiamo qui. Grazie per il patto.»")],
 "P6": [("P5 (Dani)", "sottovoce, prima del timer", "«La porta della cantina alle 19:40? Gabri, ti giuro, non me lo ricordo. Sono andato giù di corsa, testa nel telefono, e poi l'ho visto e da lì in poi ho il vuoto. Il ferro era giù, vicino a lui, quello sì. Ma se la porta fosse aperta o chiusa quando ci sono arrivato, non te lo so dire, e non mi invento niente. Buona domanda però. Chiedi a chi è sceso dopo di me.»")],
}
RES = {
 "P1": "- Libreria (scatole dei giochi, dietro i libri): niente. Cesta dei plaid: già vuota, P6 aveva appena preso la scatola. Divano: niente.\n- **Poltrona vicino alla libreria: sotto il cuscino una vaschetta vuota da affettato con cartellino (ERMELLINO).** L'hai annunciata e hai letto il reperto nell'app (testo nel tuo `telefono.md`). La tieni tu fino all'arrivo del dolce.\n- Armadio del corridoio: niente.",
 "P2": "- Divano: niente. Cesta dei plaid: vuota (P6 ha trovato lì la scatola di latta). Libreria: niente.\n- Vaso nell'angolo: dietro, il foglio con l'etichetta «D6 — Si apre dall'ATTO 3» già annunciato da P4, rimesso lì chiuso.\n- Poltrona vicino alla libreria: P1 ci aveva già trovato la vaschetta.\n- **Il tuo O3 (le chiavi nel cassetto del bagno di sopra) non l'ha trovato nessuno: nessuno ha aperto quel mobiletto.** Per le Regole, se dopo 7 minuti un oggetto non è stato trovato, chi l'ha nascosto guida la ricerca con «acqua, fuochino, fuoco». Gli altri sanno che l'app parlava di 3 cose; non sanno chi ha nascosto cosa.",
 "P3": "- Sei rimasta in cucina. P6 è entrato con una scatola di latta, l'ha posata chiusa sul tavolo ed è tornato in salotto. Appena sei rimasta sola hai preso lo scontrino con il canovaccio: **riuscito, nessuno ti ha vista.**\n- Dal salotto hai sentito: «Trovato» (P6, la scatola), il foglio «Atto 3» dietro il vaso (P4), e verso la fine «Trovato, poltrona vicino alla libreria» (P1). La tua scatola O2 è sul tavolo.",
 "P4": "- **Vaso nell'angolo: dietro, attaccato col nastro, un foglio piegato con l'etichetta «D6 — Si apre dall'ATTO 3».** L'hai annunciato e lasciato lì chiuso.\n- Divano, libreria, armadio del corridoio (scatole e giacche), cesto della biancheria del bagno di sopra: niente. Il tuo mazzo di chiavi non è saltato fuori.\n- La stufa: nessuno l'ha toccata (P5 ci è passato vicino a mani alzate).\n- P6 non ha risposto alla tua richiesta di fare la guardia: è venuto a cercare in salotto. Tornando in cucina: **lo scontrino non è più sul tavolo.** P3 è lì che impiatta il dolce.",
 "P5": "- Divano: niente. Vaso: dietro, il foglio «D6 — Si apre dall'ATTO 3» annunciato da P4, lasciato lì. Libreria: niente. Cesta dei plaid: vuota. Armadio del corridoio: niente.\n- La vaschetta l'ha trovata P1, sotto il cuscino della **poltrona** vicino alla libreria (nella storia tu l'avevi infilata sotto un cuscino del divano: la persona che l'ha nascosta stasera ha scelto la poltrona).",
 "P6": "- **Cesta dei plaid: in fondo, sotto il primo plaid, una scatola di latta da biscotti con cartellino.** L'hai annunciata e portata chiusa in cucina, sul tavolo. In cucina c'era P3 che preparava i piatti; lo scontrino era ancora sul tavolo in quel momento.\n- Libreria e divano: niente. Vaso: dietro, il foglio «D6 — Si apre dall'ATTO 3» annunciato da P4, lasciato lì. Armadio del corridoio: niente.\n- Sei tu ad aver trovato la scatola: tocca a te esaminarla per primo (codice del cartellino nell'app, sezione Reperti), se vuoi.",
}
for pk in P:
    pv = PRIV.get(pk, [])
    priv = "\n".join(f"- Da **{a}** ({how}):\n  {txt}" for a, how, txt in pv) if pv else "- Nessun messaggio privato per te."
    body = f"""
## Esito del round 11 — la perquisizione
**Messaggi privati ricevuti:**
{priv}

**Cosa hai trovato e visto tu:**
{RES[pk]}

**Cosa sanno tutti:** P6 ha trovato una scatola di latta (ora chiusa sul tavolo, con cartellino); P1 ha trovato una vaschetta con cartellino sotto il cuscino della poltrona; dietro il vaso del salotto c'è un foglio «Atto 3», lasciato lì. L'app parlava di «3 cose da trovare». Tornati in cucina, **lo scontrino D2 non è più sul tavolo**. Il dialogo è in `trascrizione.md`.

## Cosa succede adesso (22:10 circa, prima del dolce)
- Chi ha trovato qualcosa la esamina per primo (codici nella sezione Reperti dell'app; i fogli dell'Atto 2 si aprono) e può tenerla fino all'arrivo del dolce; poi va sul tavolo.
- Se un oggetto non è stato trovato, chi l'ha nascosto guida la ricerca con «acqua, fuochino, fuoco».
- Regola «Prendere un reperto dal tavolo»: contestazioni fatte più tardi non valgono.
- `## AD ALTA VOCE`: discussione (scatola, vaschetta, scontrino sparito, foglio dietro il vaso, e quello che vuoi).
- `## AZIONI`: **obbligatorio** `VERBALE: indico Px` (verbale dell'Atto 2). Altre azioni facoltative (aprire o esaminare quello che hai trovato, leggerlo ad alta voce, guidare o seguire una ricerca, ecc.).
- `## PRIVATO A Px`, `## DIARIO` come sempre.
- Prossimo round (13): arriva il dolce, gli oggetti vanno sul tavolo, si apre la busta dell'**Atto 3**.
"""
    write_turno(pk, "12", "Atto 2, esame dei ritrovamenti e verbale", body)
print("ok")
