# Piano della simulazione

Fasi reali del gioco (LEGGIMI §4, Scaletta dell'app) e round previsti. Un round = ogni giocatore scrive un intervento (`round/NN-Pk.md`). Il piano è indicativo: se una fase si chiude prima o serve un round in più, si adatta e si annota qui.

Lettori estratti (python random, seed 1795476750): Regole P4 · Prologo P5 · Atto 1 P6 · Atto 2 P4 · Atto 3 P1 · Finale P3 (riserva P2).

| Round | Fase | Cosa succede | Procedure da simulare |
|---|---|---|---|
| 01 | Arrivo, estrazione, nascondigli | Regole lette da P4; estrazione buste PERSONAGGIO; scheda base; nascondigli a turno (P2→P3→P5→P6→P4→P1) | ogni giocatore dichiara in AZIONI il punto esatto dei nascondigli; nessuno vede gli altri |
| 02 | Prologo (aperitivo) — apertura | Busta Prologo (TORMENTA), P5 legge ad alta voce, cartello SCENA DEL CRIMINE alla porta della cantina, parti private | presentazioni: ognuno legge «Chi sei» e dice dov'era al blackout |
| 03 | Prologo — domande libere | aperitivo, domande; i «DEVI chiedere/dire» del Prologo vanno fatti entro la fine dell'aperitivo | recapito privati |
| 04 | Prologo — chiusura + VERBALE | ultime domande; indicazione al tre (AZIONI: «VERBALE: indico Px») | conteggio, verbale riga Prologo |
| 05 | Atto 1 (primo) — apertura | Busta Atto 1 (VALANGA), P6 legge, parti private, discussione | DEVI entro la fine del primo |
| 06 | Atto 1 — discussione | interrogatori | |
| 07 | Atto 1 — PERQUISIZIONE | cucina + ingresso, 7 min, 3 cose (D1, D2, O1). Chi ha nascosto non cerca il proprio oggetto | ogni giocatore elenca fino a 5 punti cercati in ordine; risoluzione; oggetti non trovati: chi ha nascosto guida con acqua/fuochino/fuoco |
| 08 | Atto 1 — esame reperti + VERBALE | chi ha trovato legge per primo (codice reperto / apertura foglio), decide se mostrare subito; discussione; indicazione al tre | verbale riga Atto 1 (missioni Alex e Gabri) |
| 09 | Atto 2 (secondo) — apertura | oggetti trovati sul tavolo (obbligatorio all'arrivo del secondo), Busta Atto 2 (SCHELETRI), P4 legge, parti private | possibili prese dal tavolo (Vale/D2) |
| 10 | Atto 2 — discussione | DEVI entro la fine del secondo | |
| 11 | Atto 2 — PERQUISIZIONE | salotto + zona notte, 7 min, 3 cose (O2 con D3/D4, O3, O4). D5 (Atto 3) e D6 (Atto 3) vanno rimessi chiusi se trovati | come R07 |
| 12 | Atto 2 — esame + VERBALE | lettura capsula, discussione, indicazione al tre | verbale riga Atto 2 (missioni Dani, Fede, Vale, Sasha) |
| 13 | Atto 3 (dolce) — apertura | oggetti sul tavolo, Busta Atto 3 (MEZZANOTTE), P1 legge, parti private, telefono di Ludo (PIN) | tentativi PIN per telefono: 3 errori = blocco 2 minuti (un round ≈ alcuni minuti) |
| 14 | Atto 3 — PERQUISIZIONE + PIN | zona notte + intorno alla stufa, 2 fogli (D5, D6) | come R07; fogli sul tavolo prima delle arringhe |
| 15 | Atto 3 — discussione + VERBALE | | verbale riga Atto 3 (missione Sasha) |
| 16 | Arringhe + VOTO | un minuto a testa; scheda di voto (fronte + retro con le risposte delle missioni), piegata nella ciotola | prese dal tavolo ancora possibili fino alla Rivelazione |
| 17 | Rivelazione | Busta finale (DISGELO), P3 legge; spoglio schede ad alta voce; pulsante; soluzione; ognuno legge le proprie missioni e dichiara quali ha completato | |
| 18 | Conteggio | conferme/contestazioni, tabellone finale, reazioni | punteggi in stato.md |
| R | Recensioni | `round/RECENSIONE-Pk.md` e `round/RECENSIONE-Pk-senza-spoiler.md` | |

## Convenzioni di arbitraggio
- **Tempo**: un round di discussione ≈ 10-15 minuti di cena. Il blocco del PIN (2 minuti) finisce entro il round successivo.
- **Perquisizione**: in 7 minuti ognuno controlla al massimo 5 punti (dichiarati in ordine). Un oggetto si trova se il punto dichiarato coincide o è immediatamente adiacente al nascondiglio (giudizio dell'arbitro; nei casi dubbi tiro con python random, annotato). Se due cercano lo stesso punto, tiro per chi arriva prima. Dopo 7 minuti, per gli oggetti non trovati chi ha nascosto guida a voce: lo trova chi cerca in quella stanza (tiro tra i presenti).
- **«Chi ha nascosto non lo cerca»**: interpretato come «non cerca il proprio oggetto e non indica il punto», ma può perquisire il resto della zona.
- **Prese dal tavolo**: chi tenta dichiara come e quando. Probabilità base di essere visto 35%, +20% se qualcuno ha dichiarato di sorvegliare il tavolo/i reperti in quel round, −15% se avviene durante una distrazione (perquisizione, portata che arriva, lettura ad alta voce). Tiro con python random annotato. Se visto: l'osservatore lo sa nel proprio turno e deve dirlo all'inizio del proprio intervento successivo, altrimenti la contestazione non vale.
- **Sussurri**: il contenuto va solo al destinatario; nella trascrizione compare che due persone si sono appartate.
- **Documenti trovati**: chi trova legge per primo (contenuto nel suo telefono.md); quando lo mette sul tavolo o lo mostra, il testo va a tutti (trascrizione + telefono.md di chi lo vede).
