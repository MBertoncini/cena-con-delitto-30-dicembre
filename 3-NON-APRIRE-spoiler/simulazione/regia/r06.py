# -*- coding: utf-8 -*-
from comune import *
trascr(open(os.path.join(HERE, "tmp_append.md"), encoding="utf-8").read())

PRIV = {
 "P1": [("P3 (Vale)", "sottovoce, passandoti il parmigiano", "«Ok, io ho già detto che eravamo su insieme, quindi siamo coperti per tutto il blackout, perfetto. Ma il tuo messaggio del fondo \"ADESSO\" ti mette nei guai. Tu sai chi ha creato il wallet? Dimmelo a me, non lo dico a nessuno. E quell'appuntamento delle 18:45 \"ultima possibilità\"… era il tuo?»")],
 "P2": [],
 "P3": [("P2 (Sasha)", "sottovoce, mentre ti passa il parmigiano", "«Vale. Bagno, due minuti, te l'ho detto e lo ripeto. Ma tu piuttosto: Alex dice che eravate insieme in corridoio \"dalle sette meno un quarto fino alla luce\". Tutto il tempo? Sedici minuti a guardarvi in faccia con la torcia? O lui entrava e usciva dalle camere? Perché se Alex ha detto quella frase sul Fondo a me alle sei e trentacinque, e tu sei il suo alibi... pensaci. Io non ti chiedo niente, solo pensaci.»"),
        ("P4 (Fede)", "sottovoce, mentre passa il parmigiano", "«Vale, tra noi. La Torta della Nonna. Nonna Pina, giusto? Quella che faceva qui a Capodanno. Non lo dico al tavolo, giuro. Ma se Ludo aveva roba anche su di te, mi serve saperlo, perché ho la sensazione che chi aveva l'appuntamento delle 18:45 non sia chi pensiamo.»")],
 "P4": [],
 "P5": [("P1 (Alex)", "sottovoce, mentre ti passa il pane", "«Dani, facciamo un patto da persone civili. Io sulla porchetta non insisto più, giuro, il salame non te lo nomino mai più stasera. Tu mi firmi la lettera d'intenti, due secondi, sotto Vale. Non è un impegno, è una dichiarazione di interesse. E se Baitly va bene, ti metto io lo sponsor vegano. Affare?»"),
        ("P6 (Gabri)", "a voce bassa, mentre vi passate il parmigiano", "«Sì, l'ho scritta io. ...Perché dici che ti suona da 2016? Cosa ti ricordi, esattamente? Me lo dici solo a me, non lo dico a nessuno. E grazie per prima, davvero. Mi hai tirato fuori.»")],
 "P6": [("P5 (Dani)", "piano, passandoti il parmigiano", "«Gabri, il patto regge, io sto zitto sulla cucina. Ma quel messaggio adesso lo leggono tutti, ti faranno a pezzi. Dimmi a me cosa voleva tirare fuori Ludo su di te a mezzanotte, così ti aiuto a girare il discorso. È la canzone? La lettera nella capsula? Io non lo dico a nessuno, e tu sai che io ho più da perdere di te.»")],
}
OBS = {
 "P1": "",
 "P2": "Dal tuo posto vedi la porta del salotto e la stufa: in salotto non c'è nessuno, si mangia tutti in cucina.",
 "P3": "",
 "P4": "Andando a prendere l'acqua sei passato dall'ingresso e hai tastato le tasche del tuo giaccone appeso: il tuo mazzo di chiavi non c'è (ci sono solo i guanti). Nessuno ti ha notato.",
 "P5": "Il frigorifero della cucina è quello vero della serata: dentro c'è la roba della cena, non c'è nessun pacchetto «TOFU AFFUMICATO» (lo speck esiste solo nella storia).",
 "P6": "Mentre leggevi le notifiche: quando è uscito il messaggio delle 18:31 P1 ha alzato gli occhi dal piatto; alla tua riga tutti hanno guardato te. Niente di più che tu possa leggere con sicurezza.",
}

for pk in P:
    pv = PRIV[pk]
    priv = "\n".join(f"- Da **{a}** ({how}):\n  {txt}" for a, how, txt in pv) if pv else "- Nessun messaggio privato per te."
    obs = f"\n\n**Cosa noti:** {OBS[pk]}" if OBS[pk] else ""
    body = f"""
## Esito del round 05
**Messaggi privati ricevuti (durante il primo):**
{priv}{obs}

Il dialogo completo del primo è in `trascrizione.md`.

## Cosa succede adesso (21:05 circa, si finisce il primo)
- Ultimo giro di discussione del primo. Le indicazioni «DEVI» dell'Atto 1 vanno eseguite **entro la fine di questo round**.
- `## AD ALTA VOCE`, `## PRIVATO A Px`, `## AZIONI`, `## DIARIO` come sempre.
- Dopo il primo, mentre si sparecchia, c'è la **perquisizione** (round 07): zone **cucina e ingresso** (scarpiera, attaccapanni, mobiletti, cesti), 3 cose da trovare, 7 minuti col timer dell'app. Nel round 07 ti chiederò di elencare in ordine i punti precisi che controlli (massimo 5). Chi ha nascosto qualcosa non cerca il proprio oggetto. Poi, nel round 08, esame di quello che si è trovato e **verbale dell'Atto 1**.
"""
    write_turno(pk, "06", "Atto 1, fine del primo", body)
print("ok")
