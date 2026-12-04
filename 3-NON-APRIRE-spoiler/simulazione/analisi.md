# Neve Rossa — analisi della simulazione (SPOILER)

Simulazione con sei agenti-giocatori separati, ognuno con accesso solo a ciò che un giocatore reale vede, e un arbitro che ha fatto la parte dell'app, delle buste, degli oggetti e della casa. Casa simulata: baita su due piani con ingresso, cucina abitabile (tavolo da pranzo), salotto con stufa a legna, bagno al piano terra, cantina, tre camere e bagno al piano di sopra. Diciotto round di gioco più le recensioni. Fonti: `trascrizione.md`, `dialoghi.md`, `regia/stato.md`, `regia/problemi.md`, `round/*`.

---

## 1. Esito

**Estrazione** (python random, seed 1795476750): P1 Alex · P2 **Sasha (colpevole)** · P3 Vale · P4 Fede · P5 Dani · P6 Gabri.

**Verbali**

| Capitolo | Indicazioni | A verbale |
|---|---|---|
| Prologo | Sasha 4, Fede 1 (da Sasha), Gabri 1 (da Alex) | Sasha |
| Atto 1 | Sasha 5, Vale 1 (da Sasha) | Sasha |
| Atto 2 | Sasha 5, Gabri 1 (da Sasha) | Sasha |
| Atto 3 | Sasha 5, Fede 1 (da Sasha) | Sasha |

**Voto finale**: 6 schede su 6 per Sasha, compresa la sua. Tutte e sei con movente esatto (Fondo svuotato il 14/11/2021 con la foto delle parole, ultimatum di Ludo alle 18:45) e dinamica esatta (ferro da stiro durante il blackout, lettera strappata dalla mano, risalita alle 18:58 con la capsula, lettera nella stufa). **Tutti avevano ragione.** Nessun ribaltamento in tutta la serata: la colpevole è stata la prima indiziata dal primo verbale.

**Tabellone finale** (dopo due decisioni del tavolo a maggioranza 5-1: l'autovoto della colpevole non vale; la missione 3 di Gabri vale)

| Personaggio | Scheda | Missioni | Totale |
|---|---|---|---|
| Alex (P1) | 6 | 6 (segreto, Fede, firme, verbale A1) | **12** |
| Dani (P5) | 6 | 6 (segreto, Gabri, biglietto, verbale A2) | **12** |
| Gabri (P6) | 6 | 6 (segreto, Alex, lettera*, verbale A1) | **12** |
| Vale (P3) | 6 | 6 (segreto, Dani, scontrino, verbale A2) | **12** |
| Fede (P4) | 6 | 6 (segreto, Vale, chiavi, verbale A2) | **12** |
| Sasha (P2) | 0 (6 chiesti con l'autovoto, negati) | 2 (solo il frammento) | **2** |

\* convalidata dal tavolo nonostante «prima di stasera».

Vittoria **ex aequo a cinque**. Missioni degli innocenti: 20 su 20 riuscite. Missioni della colpevole: 1 su 4.

**Prese dal tavolo**: 3 tentativi, 3 riusciti senza testimoni (Vale lo scontrino e Fede le chiavi restando soli in cucina durante le perquisizioni; Sasha il frammento durante la compilazione delle schede).

---

## 2. Andamento e tempi (stima in tempo reale)

| Fase | Round | Durata stimata |
|---|---|---|
| Arrivo, lettura Regole, estrazione, nascondigli | 1 | 35-40 min (nascondigli da soli 15-20 min) |
| Prologo (lettura, presentazioni, aperitivo, verbale) | 2-4 | 40 min |
| Atto 1 (lettura, discussione, perquisizione, esame, verbale) | 5-8 | 50 min |
| Atto 2 | 9-12 | 50 min |
| Atto 3 (lettura, telefono, perquisizione, verbale) | 13-15 | 40 min |
| Arringhe, voto, Rivelazione, conteggio | 16-18 | 45 min |
| **Totale** | | **circa 4 ore e mezza** (il LEGGIMI ne prevede 3 e mezza) |

Ritmo: il Prologo e l'Atto 1 sono i più vivaci ma pieni di domande ripetute; l'Atto 2 «ad alta voce» è il più povero di novità; l'Atto 3 è densissimo (capsula già aperta, telefono, stufa, perquisizione, verbale, arringhe, voto).

Momenti più riusciti secondo i giocatori: le testimonianze incrociate del blackout; la tazza col sole; il biglietto del latte d'avena trovato proprio da Dani; le lettere della capsula; lo sblocco del telefono in cinque nello stesso istante e il silenzio dopo la nota vocale; i furti dal tavolo («due volte la guardia era il ladro»); il «Dopo».

---

## 3. Sintesi delle recensioni dei giocatori

| Giocatore | Complessivo | Giallo | Personaggio | Meccaniche | App/materiali | Ritmo | Divertimento |
|---|---|---|---|---|---|---|---|
| P1 Alex | 7,5 | 7 | 9 | 6,5 | 8 | 7 | 8,5 |
| P2 Sasha | 7 | 8,5 | 7 | 6 | 7,5 | 7,5 | 8 |
| P3 Vale | 7 | 6,5 | 8 | 7 (missioni 5) | 7,5 | 6,5 | 8,5 |
| P4 Fede | 7 | 6,5 | 8,5 | 7 | 7,5 | 7 | 8 |
| P5 Dani | 7,5 | 6,5 | 9 | 7 (missioni 5) | 8 | 7,5 | 9 |
| P6 Gabri | 7,5 | 7,5 | 8,5 | 6,5 | 7 | 7 | 8 |
| **Media** | **7,25** | **7,1** | **8,3** | **6,7** | **7,6** | **7,1** | **8,3** |

**Punti di accordo unanime**
- La regola sulle bugie (innocente non mente su ciò che ha visto, se interrogato direttamente) è la meccanica migliore: produce deduzioni vere (alibi reciproco di Alex e Vale; porta della cantina che cigola una volta sola).
- Gli indizi distribuiti tra giocatori e le testimonianze incrociate del blackout funzionano «come un orologio»; ognuno si ritrova nella Rivelazione.
- I segreti comici (BaitBot/Ivano, torte del discount, speck «tofu affumicato», sacco a pelo, canzone copiata) e le lettere del 2016 sono la parte più divertente.
- Il giallo è **troppo leggibile**: la colpevole è a verbale dal Prologo con 4 voti su 6 e non esce più dal mirino.
- Il **punteggio non distingue**: missioni facili, nessuno spareggio, pareggio a cinque.
- **Autovoto del colpevole** e **spareggio** non regolati.
- «Prendere un reperto dal tavolo» si riduce a «resta solo in cucina durante la perquisizione».
- Manca una **pianta della casa della storia**: decine di minuti su «il bagno è vicino alla cantina?», «dalla cucina si passa dall'ingresso?».

**Punti segnalati da alcuni**
- Colpevole: ruolo il più divertente ma senza vie d'uscita; le sue missioni crollano tutte insieme quando viene scoperto (P2).
- Il «namasté» sul biglietto rende inutile il suggerimento di attribuirlo a Dani (P2, P5).
- La scheda di Fede promette di tirare fuori la carta dalla stufa al dolce, ma il materiale non c'è (P4).
- Nota vocale con il femminile, PIN troppo facile, telefono e D6 «danno la soluzione già pronta» (P6, P5).
- Vale: aggancio «la lettera dei churros» senza contenuto per due atti (P3).
- Timido: le schede con orari precisi e i «DEVI chiedere» gli danno spazio; le raffiche di domande lo schiacciano (P6).
- Nascondigli scelti dai giocatori scambiati per fatti della storia (P5).
- Regole lette tutte all'inizio: lunghe, metà tavolo distratto (P1, P3).

Lo consiglierebbero tutti e sei a un gruppo di amici che ama recitare, non a chi cerca un giallo difficile, con due righe aggiunte a mano alle Regole (spareggio, colpevole e scheda di voto).

---

## 4. Problemi, riordinati per gravità

Numeri tra parentesi = voce in `regia/problemi.md`. «Verificato» = controllato sui sorgenti (`contenuto.py`, `stampe.py`, `TRAMA-E-SOLUZIONE.md`).

### ALTA (incidono sul risultato o sul senso della partita)

1. **Il colpevole può votare sé stesso** (53). Regole: «ognuno compila la scheda»; Rivelazione: «+3 a chi ha accusato Sasha». Nessuna esclusione. Il colpevole scoperto guadagna di più votandosi (6) che con tutte le sue missioni. Il tavolo ha dovuto decidere a maggioranza. *Verificato* (RULES, FINALE_REVEAL).
2. **D5 rende pubblici tutti i segreti prima del voto** (50). La scaletta elenca in chiaro i segreti di cinque personaggi e si apre nell'Atto 3: tutte le missioni «scopri il segreto di X» (10 punti in totale) diventano gratuite. *Verificato* (stampe.py, D5).
3. **Il colpevole è indicato troppo presto e non ha uscite** (23, 27, 35, 20). Al Prologo bastano due testimonianze che le schede del Prologo già contengono (Gabri: salotto vuoto alle 18:52; Fede: passi dalla cantina alle 18:58) e che l'obbligo di verità costringe a dire se interrogati. Poi nell'Atto 1 arrivano palo santo (letto dalla colpevole stessa nel proprio «Chi sei») e il biglietto firmato «namasté» e col sole. La difesa suggerita (pausa bagno) arriva come correzione tardiva. Risultato: 4 verbali su 4 e 6 schede su 6 sulla stessa persona. Le false piste (Fede, Gabri, Alex) spostano i moventi ma non il sospetto. *Verificato.*
4. **Punteggio piatto e senza spareggio** (56, 58). Con il colpevole trovato da tutti, la scheda dà 6 a tutti; le missioni «non ammettere», «non a verbale» e «scopri il segreto» sono quasi automatiche. Cinque ex aequo. Le Regole: «Vince chi ha più punti». *Verificato.*

### MEDIA (confondono, richiedono una decisione del tavolo o danno informazioni involontarie)

5. **Il pronome della nota vocale rivela il genere del colpevole** (47). «Alle 18:45 **le** ho dato appuntamento», mentre la TRAMA dichiara personaggi neutri di genere. In un gruppo misto restringe i sospetti per genere del giocatore. Qui l'hanno citato quattro giocatori nelle arringhe. *Verificato* (contenuto.py, PHONE).
6. **«Non riguarda mai chi lo nasconde» è falso per D5 e O2** (36). Dani nasconde la scaletta che contiene «DANI: porchetta-gate + tofu affumicato»; Vale nasconde la capsula con la propria lettera. I giocatori usano la regola come deduzione. *Verificato* (TRAMA §5, BASE, stampe.py).
7. **Prese dal tavolo troppo facili nei momenti morti della scaletta** (43, 54, 6, 32). Perquisizione e compilazione delle schede creano finestre perfette; chi ha nascosto in una zona ha anche il pretesto per non cercare. 3 su 3 riuscite. In più la missione di Vale dipende da chi trova lo scontrino (qui la colpevole se l'è tenuto in tasca un round).
8. **Annunciare o no un ritrovamento** (31, 42). Le Regole permettono di tenere per sé un oggetto, ma l'app dice quante cose ci sono e chi ha nascosto deve guidare se un oggetto «non è stato trovato»: il nascondente non sa se è stato trovato in silenzio. Nell'Atto 2 un foglio dell'Atto 3 trovato per caso si confonde con il conteggio delle «3 cose».
9. **Contraddizione tra le istruzioni di nascondiglio e il riquadro di sicurezza** (8). D6 «vicino alla stufa… nel cesto della legna, sotto il bordo del tappeto» contro «lontano da fiamme, stufe e prese… lontano da dove si cucina»; D1 «dietro il frigorifero»; D2 «in cucina» in una cucina abitabile. Effetto in partita: D6 messo a 3 metri, visto già nell'Atto 2, la perquisizione dell'Atto 3 si è ridotta ad «andare a prenderlo». *Verificato* (BASE, HIDE_RULES).
10. **La stufa promessa** (45). La scheda di Fede (Atto 2) e il testo dell'Atto 3 («adesso si può guardare nella cenere con l'attizzatoio») invitano ad aprire la stufa vera, che non contiene niente. Il giocatore che l'aveva promesso «resta col cerino in mano».
11. **Manca una pianta della casa della storia** (28). Gli alibi dipendono da percorsi (ingresso–cantina–bagno–salotto–scala–cucina) che le schede danno per scontati e che cambiano con la casa reale.
12. **Gli obblighi «DEVI» si possono anticipare e diventano ripetizioni** (20). Fede (passi delle 18:58) e Gabri (salotto vuoto) hanno detto nel Prologo cose previste per l'Atto 1 e l'Atto 3, perché le parti private del Prologo le contenevano già. Il ritmo di rivelazione progettato salta.
13. **Missione 3 di Gabri: «prima di stasera»** (41, 55). Il bersaglio (Alex e Vale, lettura durante il blackout) è «stasera» nella storia; alla domanda diretta entrambi hanno risposto «prima di stasera mai». Convalidata solo per decisione del tavolo. *Verificato* (PRIV prologo gabri).
14. **Omissione o bugia negli alibi condivisi** (15) e **«visto» o «sentito»** (21): zone grigie della regola sulle bugie.
15. **Colpevole che deve guidare la ricerca di un oggetto** (42): la regola affida l'onestà proprio a chi ha più interesse a tacere (qui la colpevole l'ha fatto, perché le conveniva).
16. **Missione del frammento affidata al caso** (51): D6 è stato preso da un altro al minuto zero; la colpevole è riuscita solo durante il voto, con un tiro al limite.
17. **Orario dello stacco della ciabatta** (1, 17). Vedi sezione 5.
18. **Ring light in mano e spina nella ciabatta** (2, 39). Vedi sezione 5.

### BASSA (dettagli, ritmo, chiarezza)

19. Chi nasconde legge il codice del cartellino (3, 10).
20. Il cartellino non dice l'atto (9).
21. «Chi ha nascosto non cerca»: tutta la zona o solo il proprio punto? (4).
22. D6 (Atto 3) nel salotto perquisito nell'Atto 2, mentre l'Atto 2 avvisa solo per la zona notte (5).
23. Microfono di Ludo in due posti (7).
24. Nascondigli lunghi e Regole lette tutte all'inizio (11).
25. Stanza d'attesa durante i nascondigli: dai rumori si capisce chi sale (12, 19).
26. Torcia di Fede dopo le 19:50 con il telefono morto alle 18:55 (14).
27. Costume di Dani (cuffiette) uguale all'oggetto chiave dell'alibi di Sasha (16).
28. Orari della finzione sovrapposti a quelli reali (18).
29. Indizio vaniglia/ring light rivelato dalla presentazione stessa (22).
30. Bagno del piano terra «conteso» tra Fede e la difesa suggerita a Sasha (24).
31. Domande ripetute da quattro persone (25).
32. Frigo vero e speck finto (26).
33. Il segreto minore di Gabri soddisfa la missione di Dani appena confessato (30).
34. Il biglietto trovato da chi doveva esserne sospettato (33).
35. Segreto di un innocente esposto da chi trova il documento (34).
36. «La lettera dei churros» annunciata senza contenuto (37).
37. Nascondigli dei giocatori trattati come fatti della storia (38).
38. Vaschetta: divano nella storia, poltrona stasera (44).
39. Capsula che arriva quando il caso è già ricostruito (46).
40. PIN troppo facile (48).
41. Difesa suggerita al colpevole debole davanti alla nota vocale (49).
42. Ogni perquisizione ha richiesto la guida «acqua, fuochino» (52).
43. Confessare dopo il voto è lecito: va scritto (57).
44. Dicitura «Va nel sacchetto del delitto · non aprire» sui fogli: è un'istruzione per chi prepara, ma la leggono i giocatori (segnalato da P6).
45. Il cuscino da meditazione esiste nella storia ma non nelle case reali (segnalato da P1, P3, P5, P6).

### Non problemi del gioco

- **Riquadri duplicati nel Prologo** (13): errore dello script di trascrizione della simulazione, non dell'app. Corretto e comunicato.
- **«18:35 in salotto» contro «in corridoio»** (29): improvvisazione della colpevole; la sua scheda non indica il luogo.
- **L'alibi reciproco inattaccabile** (40): conseguenza logica delle regole, voluta dalla storia; va solo saputo.

---

## 5. Incongruenze di trama: verifica sui sorgenti

| # | Segnalazione | Esito | Dove |
|---|---|---|---|
| 1 | Gabri stacca la ciabatta alle 18:54 (scheda) contro 19:01 (TRAMA §3); con lo stacco alle 18:54 il salvavita dovrebbe tenere da allora, invece tiene alle 19:03 | **Confermata** (scheda contro documento organizzatore; al tavolo spiegata da Fede «al buio cercavo la leva») | PRIV prologo gabri; TRAMA §3 |
| 2 | Gabri scende «con la ring light ancora in mano» e urta Dani con «un cerchio rigido», ma il reperto O1 ha ancora quattro spine attaccate, ring light compresa; e la scheda dice «stacchi tutto dalla ciabatta» | **Confermata** (un giocatore l'ha aggirata: «ho staccato le spine dal muro, non dalla ciabatta») | PRIV prologo gabri; REPERTI O1 |
| 3 | Microfono sceso in cantina con Ludo alle 18:43 e poi «zaino con il microfono sul letto» | **Confermata, minore** | PRIV prologo alex/vale; ATTO2_SHARED |
| 4 | Torcia di Fede dopo il telefono al 2% | **Confermata, minore** (risolvibile con «torcia frontale») | PROLOGO_SHARED; PRIV prologo fede |
| 5 | Pronome femminile nella nota vocale contro personaggi neutri di genere | **Confermata** | PHONE; TRAMA §2 |
| 6 | «Nessuno nasconde un oggetto che lo riguarda» | **Falsa per D5 (Dani) e O2 (Vale)** | TRAMA §5; BASE; stampe.py |
| 7 | Vaschetta «sotto un cuscino del divano» (Dani) e istruzione di nascondiglio «divano o poltrona» | **Confermata, minore** | PRIV prologo dani; BASE gabri |
| 8 | Nascondigli vicino alla stufa e al frigo contro il riquadro di sicurezza | **Confermata** | BASE alex, fede; HIDE_RULES |
| 9 | «18:35 in salotto» (Alex) contro «corridoio» (Sasha) | **Non confermata**: la scheda di Sasha non dà il luogo | PRIV prologo sasha |
| 10 | Il ricordo di Alex «il portafoglio lo creò Gabri» | **Voluto** (falso ricordo), ma Gabri non ha nella scheda alcun appiglio per rispondere | PRIV prologo alex |
| 11 | Timeline della Rivelazione rispetto alle testimonianze (Fede in bagno 18:47-18:50, Sasha scende 18:46, porta che cigola una sola volta alle 18:58, Dani sale alle 19:00 passando dietro Sasha) | **Coerente** | FINALE_REVEAL |
| 12 | «L'affumicato» nell'alibi Gabri-Dani citato dalla Rivelazione ma «mai detto al tavolo» (P3) | **Non è un'incongruenza**: è nella scheda di Gabri, che l'ha detto solo in privato | PRIV prologo gabri |

---

## 6. Indizi o informazioni che nessuno poteva capire

- **Per chi Ludo ha scritto la canzone**: aperto per scelta; due giocatori ci hanno girato intorno senza appigli.
- **Il nastro della capsula «già tagliato prima di stasera»**: si spiega solo con la foto delle 9:14, ma per un round è stato usato contro Fede (chiavi): falsa pista involontaria.
- **Il ricordo di Alex su chi ha creato il portafoglio**: falso per scheda, non verificabile da nessuno fino alla Rivelazione.
- **«Mamma, 18:10: hai acceso la stufa?»**: colore, ma tre giocatori l'hanno letto come indizio (su Fede o sulla stufa).
- **Porta della cantina aperta o chiusa alle 19:40**: chiesto a Dani, la scheda non lo dice.
- **Posizione del bagno del piano terra e percorsi tra le stanze**: decisivi per gli alibi, non definiti.
- **Cosa contiene la lettera di Vale**: annunciata due atti prima di poterla leggere.

---

## 7. Missioni ambigue

| Missione | Ambiguità | Come l'ha risolta il tavolo |
|---|---|---|
| Gabri 3 «prima di stasera» | La lettura bersaglio è avvenuta la sera stessa | Valida a maggioranza (5-1) |
| Sasha 2 «+1 per ogni persona che vota qualcun altro» | Conta il voto del colpevole? | Irrilevante (0 voti altrui) |
| Scheda del colpevole | Può votarsi e prendere 3+2+1? | No, a maggioranza (5-1) |
| «Non ammettere il segreto» (tutti) | Vale ammettere dopo il voto? Vale negare con la prova sul tavolo? | Sì e sì: tutte valide; la missione diventa un tecnicismo dopo D5 |
| Dani 2 «un segreto di Gabri» | La Rivelazione accetta anche il blackout, che Gabri confessa da solo nell'Atto 1 | Valida |
| Fede 3, Vale 3, Sasha 3 (prese dal tavolo) | Chi trova l'oggetto con la missione può tenerlo? Va prima messo sul tavolo? | I giocatori hanno scelto di passare dal tavolo; tutte riuscite |
| Alex 3 (firme) | Nessuna, ma è facile | Riuscita al Prologo |
| «Non a verbale» | Nessuna, ma gratis se il verbale va sempre alla stessa persona | Riuscite tutte per gli innocenti |

---

## 8. Correzioni proposte (in ordine di priorità)

1. **Regole, voto**: aggiungere «Chi è colpevole non prende punti dalla scheda di voto» (oppure: compila la scheda indicando un innocente e prende +1 per ogni voto che quell'innocente riceve). Precisare se il proprio voto conta per «voti sbagliati».
2. **Regole, spareggio**: per esempio «a parità vince chi ha indicato il colpevole al verbale più volte; poi chi ha più missioni; poi ex aequo».
3. **Bilanciamento del colpevole** (contenuto.py):
   - togliere dal Prologo di Gabri il dettaglio «il salotto ti è sembrato vuoto» (lasciarlo all'Atto 3 com'è previsto) e dal Prologo di Fede i passi delle 18:58 (lasciarli all'Atto 1);
   - togliere «namasté» dal biglietto D1 (bastano verde e sole) oppure togliere dalla scheda della colpevole il suggerimento «verrà attribuito a Dani»;
   - dare al palo santo un secondo portatore innocente (per esempio Vale che è passata in salotto alle 17:30 per la cioccolata e ci è rimasta);
   - rafforzare una falsa pista già nell'Atto 1 (Fede: chiavi o sacco a pelo in un reperto dell'Atto 1; oppure un minuto di silenzio nelle sue imprecazioni);
   - missioni della colpevole che possano riuscire anche da scoperta (es. «+1 per ogni verbale in cui almeno due persone indicano un altro»).
4. **D5**: aprirlo solo dopo il voto, oppure togliere dalla scaletta i dettagli dei segreti (lasciare «1) ALEX… 2) VALE…»), oppure rendere le missioni «scopri il segreto» verificabili su un dettaglio che D5 non contiene.
5. **Nota vocale** (PHONE): «Alle 18:45 ho dato appuntamento in cantina a quella persona».
6. **Nascondigli** (BASE): D6 «nel salotto, a non meno di un metro dalla stufa: dietro un vaso, sotto il bordo del tappeto dal lato opposto»; D1 «in un pensile o un cassetto che stasera non serve»; via «dietro il frigorifero». Dani non nasconde D5 (scambiare con un foglio che non lo nomina); spostare O2 a un giocatore senza lettera dentro o riformulare la regola: «quello che nascondi non è una prova contro di te».
7. **Ritrovamenti**: «Chi trova dice "trovato" e da dove; può tenere il contenuto per sé fino alla portata successiva». A fine timer chi ha nascosto controlla il proprio punto.
8. **Prese dal tavolo**: «durante perquisizioni e voto i reperti stanno nella ciotola al centro e non si toccano» oppure «al tavolo resta sempre qualcuno senza missioni di sparizione».
9. **Stufa**: nell'Atto 2 di Fede «al dolce cercatelo intorno alla stufa» e nell'Atto 3 «la stufa non si apre: il frammento è il foglio da trovare intorno».
10. **Gabri**: scheda «18:54, stacchi le spine dal muro: la ciabatta, con tutto attaccato, la porti via alle 19:10»; allineare TRAMA §3; missione 3 «prima della cena» o «durante il blackout».
11. **Pianta**: una pianta schematica della baita di Ludo nella busta del Prologo, con la nota «se la vostra casa è diversa, valgono questi percorsi».
12. **Regole sulle bugie**: «Puoi tacere, non puoi negare» e «vale per ciò che hai visto, sentito o toccato».
13. **«DEVI» con «se non l'hai già detto»**; un giro ordinato di domande (una a testa) all'inizio del Prologo.
14. **Dettagli**: torcia frontale di Fede; microfono di Ludo; «se non c'è, immaginate un cuscino da meditazione sul tappeto»; contenuto della lettera di Vale già nel Prologo; l'atto scritto anche sul cartellino; dicitura dei fogli «non aprire fino all'atto indicato» al posto di «va nel sacchetto del delitto».
15. **Nascondigli in due turni** (tre persone alla volta in zone diverse) o prima dell'arrivo degli ospiti; ripetere la regola sulle bugie nel testo del Prologo.
16. **PIN**: legarlo a un dettaglio che si incrocia tra due documenti (per esempio la data del primo Capodanno citata solo in una lettera).
