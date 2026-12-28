# Future Implementazioni

### Mappa interattiva con tutti i posti di cui si sa il luogo preciso e la data (anche approssimativa) per vedere nel tempo in quali zone geografiche si sono concentrati più casi e di che tipo

### Curiosità del giorno dalla cartella /funfacts da affiancare a «Oggi nella storia»

### Licenze e diritti sui documenti (28 dicembre 2026)

Codice in GPL-3.0-or-later, testi e dati in CC BY-SA 4.0, nessuna licenza del progetto sui PDF: vedi `LICENZE.md`. L'art. 5 della legge 633/1941 esclude dalla tutela i testi degli atti ufficiali (letto su Brocardi, da confrontare con Normattiva). Restano da chiarire i PDF che non sono chiaramente atti ufficiali:

- [ ] **Conferenze di Eugenio Cefis (1972-1974):** discorsi privati, probabilmente ancora protetti. Cercare chi ne ha i diritti o una copia ufficiale da collegare.
- [ ] **Biografia di Pietro Scaglione (CSM):** profilo biografico, non chiaramente un atto ufficiale. Cercare le condizioni di riuso del sito del CSM.
- [ ] **Senato, condizioni di riuso:** non lette, il sito ha rifiutato l'accesso automatico (errore 403). La Camera indica CC BY-NC-ND 4.0 per i contenuti del proprio sito (https://comunicazione.camera.it/policy/avvisolegale).
- [ ] **PDF tolti:** restano nella cronologia Git, come gli Atti del Convegno di Palermo. Decidere se riscriverla.

### Gioco «L'impiccato» (aggiunto il 22 dicembre 2026)

Le persone del gioco sono generate da `.agents/skills/democr_history/scripts/update_hangman_people.py`: lo script legge i link `[[...]]` dell'archivio, chiede a Wikipedia dove portano (così unisce gli alias, per esempio «Salvatore Riina» e «Totò Riina») e a Wikidata chi è una persona, poi scrive in `OpenChronichles.html`, tra i marcatori «INIZIO/FINE ELENCO GENERATO», le persone citate in almeno due schede (oggi 100 su 165). Il gioco ricalcola i primi 50 a ogni caricamento.

- [ ] Dopo ogni lotto di schede nuove rilanciare `update_hangman_people.py --scrivi`: le persone che entrano nell'archivio senza un link `[[...]]`, o con un link a una voce inesistente, non vengono riconosciute.
- [ ] Gli alias presi da Wikidata comprendono soprannomi ed epiteti («La Belva», «Il Duce», «Re Soldato»): contano per la classifica e si oscurano. Finora non falsano i conteggi, ma vanno controllati nella classifica stampata dallo script.
- [ ] Il cognome si oscura ovunque compaia, anche quando indica altro: «Borghese» copre anche il settimanale *Il Borghese*, «Giuliano» anche Boris Giuliano, «Madonia» sia Antonino sia Francesco. Il gioco così nasconde troppo, mai troppo poco.
- [ ] Guido Salvini è 3° perché la sua ordinanza del 1995 è citata come fonte in molte schede, non come protagonista. Valutare se escluderlo o se contare solo le schede in cui è il soggetto.
- [ ] Possibile automazione: un passo settimanale nel workflow dei link che lanci lo script e segnali se l'elenco nel gioco non è aggiornato.

### Gioco «Passo falso» (aggiunto il 26 dicembre 2026)

Il gioco chiede come è successo un evento. Le domande sono in `OpenChronichles.html`, tra i marcatori «INIZIO/FINE DOMANDE PASSO FALSO»; le regole per scriverle sono in `SKILL.md`, sezione 1, punto 7.

**Situazione al 27 dicembre 2026:** scritti dieci lotti, 80 domande su 209 schede; bastano per la prima versione. I lotti dall'undicesimo in poi sono proposte senza urgenza, elencate qui sotto.

| Tipo | Domande |
|---|---|
| attentato | 39 |
| partito | 10 |
| cattura | 9 |
| scoperta | 8 |
| fuga | 5 |
| sequestro | 5 |
| fallito (attentati falliti) | 4 |

Ogni partita comincia dalle domande non ancora uscite: il browser ricorda quelle già comparse e, finito il giro, tiene in fondo le ultime 20.

- [ ] **Lotti mancanti (5-8 domande ciascuno).** È una proposta: ogni evento entra solo se una fonte aperta ne descrive il «come», altrimenti si sostituisce. L'archivio ha 209 schede, 80 già usate.
  - [ ] **Undicesimo lotto, fondazioni (tipo «partito»):** Giovine Italia 1831, CLNAI 1944, agenzia OP 1968, Collettivo Politico Metropolitano 1969, nuova Avanguardia Nazionale 1970, Gran Loggia Regolare d'Italia 1993.
  - [ ] **Dodicesimo lotto, nuovo tipo «svolta» (come cambia un governo o passa una legge):** svolta di Salerno 1944, quarto governo De Gasperi 1947, legge elettorale 1953, elezione di Gronchi 1955, operazione Milazzo 1958, dimissioni di Leone 1978, crisi del governo Prodi 2007, dimissioni di Berlusconi 2011.
  - [ ] **Tredicesimo lotto, catture e scoperte:** Fumagalli 1974, Buscetta 1984, Contrada 1992, scoperta del Golpe Borghese 1971, inchiesta Beolchini 1967, crac Sindona 1974.
  - [ ] **Quattordicesimo lotto, servono prima schede nuove:** «fallito» ha solo quattro domande, «sequestro» e «fuga» cinque, e l'archivio non offre altri eventi adatti. Idee da verificare: sequestro del generale Dozier (1981), fuga di Herbert Kappler dal Celio (1977).
  - Esclusi: eventi dalla dinamica contesa (Mattei, Pinelli, Argo 16, Pasolini, Ustica, Calvi, Achille Lauro, Pisciotta), delitti privati recenti (Cogne, Erba, Garlasco, Avetrana, Yara Gambirasio), schede senza data finché non ne hanno una.

Questioni aperte sulle domande già scritte:

- [ ] **Decimo lotto, fonti deboli:** l'inganno alle guardie di Porzûs è solo in Wikipedia, che cita Bianchi e Silvani 2012 e Cresta 1969: cercare la sentenza di Lucca del 1952. La dinamica del Pilastro è in un articolo de «L'Unione Sarda» del 2021; per Wikipedia i Savi sparano dopo un sorpasso dei carabinieri: cercare la sentenza di Bologna.
- [ ] **Decimo lotto, atti utili alle schede (non toccate) e a `Documents/`:** per Bontate, ordinanza-sentenza del maxiprocesso, Doc. XXIII n. 9, XIX legislatura, tomo III, pp. 2539-2541 e 2547 (27 MB, https://documenti.camera.it/_dati/leg19/lavori/documentiparlamentari/IndiceETesti/023/009_t03/INTERO.pdf). Per Ciaccio Montalto, Iadeluca, vol. IX, p. 12 (67 MB, https://www.pami.info/stragismo/mafie/Istituzioni_contro_le_mafie_vol_IX_Montalto.pdf): otto colpi di mitraglietta e quattro di pistola. Per Canepa, Battaglia 2016, pp. 73-78 (http://nuovomeridionalismostudi.altervista.org/wp-content/uploads/2016/05/Documenti-Battaglia-65-82.pdf): la Prefettura e il SIM discordano sulla bomba a mano.
- [ ] **Discordanze emerse, non ancora nelle schede:** Italicus, la sentenza-ordinanza Grassi (1994) parla di tritolo, nitrato di ammonio e termite e di treno n. 1468, la scheda di amatolo e di treno 1486. Ciaccio Montalto, gli sparatori sono almeno due per gli inquirenti (Iadeluca, p. 12), tre per Wikipedia, quattro per «la Repubblica» del 31 ottobre 1984. Carnevale, la Relazione Carraro dà in un elenco il 6 marzo 1955 (p. 154) e più avanti il 16 maggio (p. 156).
- [ ] **Nono lotto, atti da aggiungere a `Documents/`:** relazione antimafia su mafia e banditismo (1972), con la sentenza di Viterbo su Portella (17 MB, http://legislature.camera.it/_dati/leg05/lavori/stampati/pdf/023_002225.pdf); sentenza Kappler n. 631 del 1948 (il sito del Ministero della Difesa non la mostra più, copia su https://web.archive.org/web/2016/http://www.difesa.it/Giustizia_Militare/rassegna/Processi/Kappler/Pagine/02sentenza631.aspx); Cassazione, Sezioni unite, 20 ottobre 1992 su Calabresi (copia archiviata di misteriditalia.it). Servono anche alle rispettive schede, che oggi non le citano.
- [ ] **Via Rasella, ora dell'attacco:** verso le 15 per la sentenza Kappler, 15:52 per Wikipedia. Il gioco non indica l'ora.
- [ ] **Passi di Wikipedia senza nota:** Ambrosoli (scena sotto casa, condanna di Sindona), Gladio (accesso agli archivi), Occorsio, Rapido 904 (portabagagli e radiocomando), viale Lazio (divise da finanzieri), Savi (date degli arresti), Pacciardi, Amato. Sono i primi da confermare con un atto. Le altre note sono riferite, non lette: aprire per prime la Polizia di Stato su Giuliano e l'archivio del Senato sul MSI.
- [ ] **Fonti di Wikipedia nelle schede:** in `fonti` le voci di Wikipedia sono ancora indicate senza le loro note. Applicare la regola quando si riapre una scheda.
- [ ] **Ottavo lotto, dinamiche da confermare:** Sossi (sacco e furgone), Savi (targa illeggibile), Amato, Costa, Fava, Rostagno e l'espulsione di Pacciardi poggiano su Wikipedia. Servono le sentenze.
- [ ] **Rosa dei Venti, atto giudiziario sulla consegna:** cercare la sentenza della Corte d'assise di Bologna su Paolo Bellini: «Domani» ne pubblica un estratto secondo cui Porta Casucci si presenta spontaneamente alla polizia (https://www.editorialedomani.it/amos-spiazzi-e-il-mistero-poco-indagato-della-rosa-dei-venti-nplm712u). Il PDF https://www.parlamento.it/service/PDF/PDFServer/BGT/909683.pdf, che nomina Porta Casucci, si scarica danneggiato e non è stato letto.
- [ ] **Boris Giuliano e Lima, dinamica:** gli spari mentre paga il caffè e la fuga a piedi di Lima sono solo in Wikipedia; la Cassazione su Lima (p. 5) conferma la motocicletta. Servono le sentenze di merito.
- [ ] **Piazza Fontana, collocazione della bomba:** timer e borse sono nell'ordinanza Salvini (p. 118), il salone pieno di clienti solo in Wikipedia. Serve un atto con la perizia.
- [ ] **Occorsio, Rapido 904 e Graviano:** la dinamica dell'agguato, la bomba caricata a Firenze e fatta scoppiare con il radiocomando, la cena al ristorante sono solo in Wikipedia. Servono le sentenze.
- [ ] **Achille Lauro, inizio del dirottamento:** domanda scartata. Per Wikipedia italiana i dirottatori sono sorpresi da un membro dell'equipaggio mentre maneggiano le armi; per Wikipedia inglese la giustizia italiana non ha creduto a questa versione, che era quella di Abu Abbas. Cercare la sentenza della Corte d'assise di Genova.
- [ ] **Moro, dinamica di via Fani:** le uniformi dell'Alitalia sono solo in Wikipedia. Sul tamponamento i brigatisti si contraddicono: Morucci lo afferma (relazione della seconda Commissione Moro, p. 20), Moretti e Fiore no. Il gioco non ne parla.
- [ ] **Cirillo, agguato nel garage di casa:** solo in Wikipedia. Serve un atto giudiziario.
- [ ] **Curcio, mitra nascosto nel pacco:** solo in Wikipedia; la relazione della seconda Commissione Moro (p. 151) dice che non sono noti tutti i dettagli dell'evasione.
- [ ] **Mario Chiesa, dinamica dell'arresto:** denuncia di Magni, sette milioni e microfono nascosto sono solo in Wikipedia. Serve un atto giudiziario.
- [ ] **Brusca, moto usata per trovare la casa:** solo in Wikipedia. In `Documents/` c'è la casa messa a disposizione da Blando (`CommissioneAntimafia-XIV-Doc23n3.pdf`, p. 54).
- [ ] **Riina, blocco dell'auto:** che Di Maggio lo riconosca è in due audizioni dell'Antimafia (26 marzo 2012, p. 26; 19 giugno 2025). Il punto in cui l'auto viene fermata è solo in Wikipedia: cercare la sentenza del Tribunale di Palermo del 20 febbraio 2006.
- [ ] **Mussolini a Dongo:** Treccani dice «nascosto in un camion di tedeschi»; ispezione della colonna e travestimento sono solo in Wikipedia.
- [ ] **Bologna, numero dei feriti:** cercare la cifra nelle sentenze di merito (Corte d'assise di Bologna 1988, appello 1994 e processi successivi), che non sono in `Documents/`.
- [ ] **Livatino, auto «speronata»:** scheda corretta il 27 dicembre 2026. Alle pp. 3-5 del volume di Iadeluca restano la moto, gli spari sull'auto e l'inseguimento nella scarpata; speronamento e ferita alla spalla, che vengono da Wikipedia, sono presentati come «un'altra ricostruzione». Manca ancora un atto: cercare la sentenza della Corte d'assise di Caltanissetta (1992). Il gioco non parla di speronamento.
- [ ] **Ambrosoli, dinamica del delitto:** il sicario che si scusa e spara sotto casa è solo in Wikipedia. Nella relazione della Commissione Sindona una ricerca per parole («Aricò», «Ambrosoli» con «ucciso» o «assassinato») non ha trovato la descrizione dell'agguato, ma il documento non è stato letto per intero. Serve la sentenza della Corte d'assise di Milano del 1986.
- [ ] **Gladio, accesso di Casson agli archivi del SISMI:** l'autorizzazione di Andreotti è solo in Wikipedia. In `Documents/`, la relazione su Gladio (p. 30) conferma soltanto l'accertamento di Casson su Peteano e i sequestri. Cercare la sentenza-ordinanza di Casson del 10 ottobre 1991.
- [ ] **Via Carini:** la dinamica (moto, auto, kalashnikov) poggia su Wikipedia. In `Documents/` c'è solo una domanda posta da un commissario in audizione (`CommissioneStragi-XIII-Doc23n64-Vol2-TomoII.pdf`, p. 680), che parla di moto e kalashnikov. Serve una sentenza di merito.
- [ ] **Capaci, esplosivo nel cunicolo:** in `Documents/` lo riferisce solo il collaboratore Calogero Ganci, che lo ha saputo dal padre (`CorteAssiseFirenze-Stragi1993-Sentenza-6Giugno1998.pdf`, p. 896). Serve la sentenza di Caltanissetta del 26 settembre 1997.
- [ ] **Chinnici, esplosione «a distanza»:** la scheda lo afferma, ma nelle pagine 4-5 del volume di Iadeluca si legge solo che l'auto parcheggiata viene fatta esplodere. Il gioco non cita il comando a distanza.
- [ ] **MSI, riunione dei gruppi del 3 dicembre 1946:** la fonte è solo Wikipedia, che rinvia all'archivio del Senato.

### Schede nuove su Sossi e sullo Stadio Olimpico (27 dicembre 2026)

- [ ] **Stadio Olimpico, atti da cercare:** copia ufficiale della sentenza Tagliavia (oggi solo la scansione di un sito privato, senza testo selezionabile: http://www.ipezzimancanti.it/download/Tagliavia%20sentenza.pdf); resoconto della Commissione antimafia con l'audizione di Vigna del 2 luglio 2002 (noto solo da Rai News; provati senza esito gli indirizzi `stenbic/24` e `stenbic/30` su documenti.camera.it); sentenze di Firenze del 23 aprile 2004 e d'appello del 2005 su Riina e Giuseppe Graviano (note solo da Gazzetta del Sud e da misteriditalia.it, newsletter 105, che danno ancora il 31 ottobre 1993).
- [ ] **Graviano, soffiata:** la telefonata del 25 gennaio ai Carabinieri di Palermo, il capitano Brancadoro e l'indagine della Procura di Firenze del 2020 sono solo nella stampa (Il Fatto Quotidiano, 21 luglio 2020 e 24 gennaio 2024). Non sono nella scheda.
- [ ] **Sossi, dinamica del rapimento:** sacco, furgone, villetta di Tortona, ricorso di Coco in Cassazione e rifiuto di Cuba, Algeria e Corea del Nord sono solo in Wikipedia. Il numero di diciotto persone viene da Alberto Franceschini (seconda Commissione Moro, p. 16). Cercare le sentenze di Torino sul nucleo storico delle Brigate Rosse e la decisione della Cassazione.

### Schede più chiare (aggiornato al 21 dicembre 2026)

**Fase 2 (schede frammentate segnalate da `check_style.py`; da 40 a 0 segnalazioni):**

- [ ] Lotto 1, in attesa di revisione: Livatino, Alpi e Hrovatin, Impastato, Buscetta, Gronchi, età giolittiana, più Rauti 1956 e Avanguardia Nazionale 1970.
- [ ] Lotto 2, in attesa di revisione: Togliatti, Rosa dei Venti, attentato al Papa, Pilastro, Prodi II, Avetrana.
- [ ] Lotto 3, in attesa di revisione: Battipaglia, Erba, Garlasco, Cogne, Beolchini/SIFAR, Achille Lauro, Ambrosoli.
- [ ] Lotto 4, in attesa di revisione: Piano Solo, «Notte dei fuochi», Mino, Nucleo di Dalla Chiesa, Pizzolungo, Verbano, Underworld, Trattativa.
- [ ] Lotto 5, in attesa di revisione: Gioia Tauro, Edilnord, FIAT, G8, Prima guerra mondiale.
- [ ] Lotto 6 (ultimo), in attesa di revisione: Brink's Securmark e Chichiarelli, Italicus, accordi SIFAR-CIA, Rapporto Pike, Spedizione dei Mille.

**Obiettivo:** stessi fatti, fonti e cautele, in un testo comprensibile a chi ha la licenza media o il diploma. Regole in `.agents/skills/democr_history/references/writing_guide.md`.

- [ ] Pilota, in attesa di revisione: Età giolittiana (1903), Operazione Milazzo (1958), Feltrinelli (1972), Peteano (1972), Italicus (1974), Livatino (1990), Banca Rasini e Fininvest (1999).
- [ ] Glossario nell'interfaccia: `glossario.json` nella radice (non in `data/`), ogni definizione con la sua fonte; nel dettaglio, prima occorrenza di ogni termine, fuori dai link.
- [ ] Lotto 1 (15 schede), in attesa di revisione: schedature del SIFAR (1963), Leone (1978), CLNAI (1944), Gran Sasso e Salò (1943), crac Sindona (1974), UDNR di Pacciardi (1964), Cassazione sulle stragi del 1993 (2002), «Golpe Bianco» (1974), Edilnord (1963), Piano Solo (1964), piano di emergenza speciale (1961), nascita del SIFAR (1949), Paolo Rossi (1966), elenchi P2 (1981), Canepa (1945).
- [ ] Lotto 2 (15 schede), in attesa di revisione: elezioni del 1994, ordinanza Salvini (1995, data corretta al 18 marzo), intervento nella Prima guerra mondiale (1915), Mattei e Cefis (1962), svolta di Salerno (1944), ordinanza Priore su Ustica (1999), Ciaccio Montalto (1983), Mario Amato (1980), Avanguardia Nazionale (1960), convegno Pollio (1965), Giovine Italia (1831), Gioia Tauro (1970), Salvo Lima (1992), crisi della lira (1964), Occorsio (1976).
- [ ] Lotto 3 (14 schede), in attesa di revisione: Gigliotti e Palazzo Giustiniani (1960), Castellano nel rapporto Nester (1944), Collettivo Politico Metropolitano (1969), processo Andreotti (1995), Andreotti rivela Gladio (1990), Fausto e Iaio (1978), morte di Salvatore Giuliano (1950), viaggio nella Grecia dei colonnelli (1968), elezioni del 1948, De Mauro (1970), scioglimento dell'OSS (1945), sentenza di Firenze sulle stragi del 1993 (1998), vertice all'Hotel delle Palme (1957), Carnevale (1955).
- [ ] Lotto 4 (15 schede), in attesa di revisione: Boris Giuliano (1979), via D'Amelio (1992), Pecorelli (1979), piano Demagnetize (1952), governo Tambroni (1960), golpe Borghese (1970), deposito Nasco di Aurisina (1972), Verbano (1980), Porzûs (1945), Piersanti Mattarella (1980), Questura di Milano (1973), Italia nel 1942, Pinelli (1969), Addaura (1989), piazza Fontana (1969).
- [ ] Scheda Moro (1978): divisa, l'ondata UFO ha ora una scheda propria (1978-11-20). Riscritta in capoversi nel lotto 7.
- [ ] Lotto 5 (15 schede), in attesa di revisione: Gaetano Costa (1980), Spedizione dei Mille (1860-61), scandalo SIFAR e nascita del SID, chiusura della Commissione stragi (2001), Supermarkets Italiani (1957), Calvi (1982), legge 801/1977, ingresso nella NATO (1949), Cassazione sulla strage di Bologna (1995), Calabresi (1972), riconoscimento UGLE (1972), Sindona (1986), Capaci (1992), strage di Bologna (1980), OSS e AMGOT in Sicilia (1943).
- [ ] Lotto 6 (15 schede), in attesa di revisione: 1848, Ambrosoli (1979), Catanzaro e iter di piazza Fontana (1979), via Fauro (1993), Pasolini (1975), arresto di Riina (1993), 25 aprile 1945, Sigonella (1985), Monaco (1938), Contrada (1992), viale Lazio (1969), Scaglione (1971), Rostagno (1988), Bolognina (1991), armistizio (1943).
- [ ] Lotto 7 (15 schede), in attesa di revisione: Chinnici (1983), inchiesta Beolchini (1967), Moro (1978), attentato al Papa (1981), apertura del Maxiprocesso (1986), via Palestro (1993), bombe del 1969, cattura di Brusca (1996), Ustica (1980), sbarco in Sicilia (1943), Portella della Ginestra (1947), inchiesta Cordova e GLRI (1993), MIS (1943), Renzo Rocca (1968), Brink's e Chichiarelli (1984).
- [ ] Lotto 8 (15 schede), in attesa di revisione: Uno Bianca (1994), via Rasella e Fosse Ardeatine (1944), accordi SIFAR-CIA (1956), G8 di Genova (2001), Fininvest (1975), Hyperion, Partito Popolare (1919), via Carini (1982), Palazzo Giustiniani (1944), liste P2 (1981), Pio La Torre (1982), Trieste (1953), Fonderie Riunite (1950), Georgofili (1993), Togliatti (1948).
- [ ] Lotto 9 (15 schede), in attesa di revisione: piazza della Loggia (1974), Alpi e Hrovatin (1994), Operazione Underworld (1942), Rapido 904 (1984), referendum del 1946, Borghese e Angleton (1945), inchiesta sul golpe Borghese (1971), De Grazia (1995), Pizzolungo (1985), Pilastro (1991), Pisciotta (1954), Trattativa (1992), Ciaculli (1963), schedature FIAT (1971), «Legge Truffa» (1953).
- [ ] Lotto 10 (13 schede), in attesa di revisione: Grande Oriente napoleonico (1805), fine della Prima guerra mondiale (1918), Piano Marzano (1960), Roatta (1945), caduta del fascismo (1943), Alto Adige (1961), Graviano (1994), Graziani (1950), scioglimento della massoneria (1925), Cassazione sul Maxiprocesso (1992), fondi del SISDE (1993), Mario Ferraro (1995), acquisto di Palazzo Giustiniani (1911).

Decisione dell'utente: la categoria «Cronaca» (arancione) resta.

Atti da cercare, emersi dalla divisione:

- [ ] **Impastato:** atti successivi al primo grado. Tolta la conferma in Cassazione, di cui non c'è riscontro.
- [ ] **Generale Mino (1977):** atti dell'inchiesta sull'incidente. Le conclusioni sono note solo dal racconto di un deputato alla Commissione Stragi.
- [ ] **Malacaria (1971):** sentenze di assoluzione.
- [ ] **Commissione interprovinciale di Cosa nostra (1975):** un atto che confermi mese e composizione. La sentenza del Maxiprocesso in `Documents/` è una scansione senza testo ricercabile: va letta a mano.
- [ ] **Semerari e Palladino (1982):** sentenze sugli omicidi.
- [ ] **Garlasco:** decisione della Corte d'appello di Brescia sulla revisione chiesta il 30 novembre 2026. Oggi la notizia viene solo dalla stampa.

Affermazioni del pilota senza riscontro nelle fonti aperte, lasciate com'erano:

- [ ] **Milazzo:** sostegno dell'ENI contro Montecatini ed Edison; legame con Luigi Sturzo. La voce Treccani non è leggibile senza abbonamento.
- [ ] **Livatino:** sequestri e confische ai clan; espressione «Tangentopoli siciliana».
- [ ] **Peteano:** i sei giovani indagati definiti «goriziani». L'elaborato parla di «piccoli pregiudicati locali».

Affermazioni del lotto 1 senza riscontro nelle fonti aperte, lasciate com'erano:

- [ ] **UDNR (1964):** Teatro Eliseo, Gino Ragno, sostegno di ambienti industriali.
- [ ] **Edilnord (1963):** serve l'atto costitutivo (Camera di commercio di Milano) per sapere chi rappresentava la finanziaria di Lugano: Carlo Rezzonico per Wikipedia, Renzo per altri siti. Per il «Fatto Quotidiano» (3 febbraio 2010) Renzo rappresenta la finanziaria della seconda Edilnord, del 1968. La scheda riporta tutto questo. La versione «liquidazione del padre e investitori lombardi e ticinesi» è tra la documentazione mancante. Consulenza Giuffrida (1997) e accordo del 2007, solo Wikipedia: servono gli atti del processo Dell'Utri di primo grado.
- [ ] **Paolo Rossi (1966):** sigla ORUR, FUAN «Caravella», studente di architettura, occupazione unitaria delle facoltà, dimissioni del rettore Papi.
- [ ] **Elenchi P2 (1981):** due ministri in carica e una quarantina di parlamentari.
- [ ] **Canepa (1945):** Giuliano colonnello dell'EVIS.
- [ ] Frasi di commento senza fonte: schedature del SIFAR («diffidenza di apparati militari atlantici»; schedature come strumento di ricatto), Cassazione 2002 («tenuta dello Stato di diritto»).

Affermazioni del lotto 2 senza riscontro nelle fonti aperte, lasciate com'erano:

- [ ] **Mattei (1962):** rimozione immediata dei relitti; relazione Savi del marzo 1963; sostegno all'FLN algerino; Cefis che orienta i gruppi pubblici verso intese con le multinazionali (le conferenze del 1972 parlano di multinazionali in generale).
- [ ] **Svolta di Salerno (1944):** ruolo del diplomatico Aleksandr Bogomolov.
- [ ] **Ciaccio Montalto (1983):** contatti con Chinnici e Falcone; riciclaggio tra Sicilia, Toscana e Milano; banche svizzere.
- [ ] **Mario Amato (1980):** nomi dei condannati in via definitiva. La Rete degli archivi per non dimenticare dice solo che «gli autori e gli ideatori» sono stati «individuati e condannati».
- [ ] **Avanguardia Nazionale (1960):** Michelini, Pisano, Campo e Perri fra i fondatori; ispirazione a Evola; legame dei manifesti «pro-cinesi» con Oltremare.
- [ ] **Convegno Pollio (1965), lotto successivo:** Giannettino Deacci presidente dell'istituto; Trinquier e Lacheroy. La cronologia Strano indica come presidenza del convegno Alagna, Nulli-Augusti e Magi Braschi.
- [ ] **Salvo Lima (1992):** servono la sentenza della Corte d'assise di Palermo del luglio 1998 e quelle d'appello (29 marzo 2000 e 10 maggio 2002): numero degli ergastoli e pene dei collaboratori vengono solo da Wikipedia. Da ricontrollare la posizione finale di Geraci e Michelangelo La Barbera, confermati nel 2002 e non ricorrenti nel 2003. Tolto Antonino Gioè dal commando: non è nella Cassazione del 2003 (pagine lette: 1-6 e 19-23), né nella sentenza di Firenze, p. 897, né nella voce Wikipedia su Lima.
- [ ] **Crisi della lira (1964):** fuga di capitali verso la Svizzera; nomi dei governi e dei ministri; pressioni della Commissione europea.
- [ ] **Occorsio (1976):** Delle Chiaie e l'Operazione Condor.
- [ ] **Giovine Italia (1831):** il programma «una, indipendente, libera e repubblicana» e il motto «Pensiero e Azione»; adesione di Garibaldi nel 1833.

Affermazioni del lotto 3 senza riscontro nelle fonti aperte, lasciate com'erano:

- [ ] **Gigliotti (1960):** pastore protestante, date 1896-1975, dignitario del Rito scozzese: nessun riscontro trovato (cercato in rete; la voce Wikipedia italiana non esiste), detto nella scheda. Tolte le tesi attribuite ai libri di Di Bernardo, mai letti. La relazione Anselmi chiama Cortini «allora Gran Maestro», Wikipedia elenca Giorgio Tron dal 29 maggio 1960: la scheda riporta le due versioni.
- [ ] **Castellano (1944):** la frase sulla «vecchia e rispettata mafia» viene da un altro dispaccio di Nester, del gennaio 1945 secondo la cronologia Strano; la voce inglese di Wikipedia rinvia a Finkelstein, p. 120. La scheda lo dice, ma il testo del dispaccio non è stato letto: cercarlo negli archivi del Dipartimento di Stato. Anche il dispaccio n. 405 prosegue oltre la p. 1122 riprodotta dall'Antimafia («Together…», fascicolo 865.01/11-2744).
- [ ] **Gladio (1990):** autorizzazione a Casson nel luglio 1990 e Forte Braschi; data del 22 novembre 1990 per la risoluzione del Parlamento europeo (la risoluzione esiste); Allied Clandestine Committee.
- [ ] **Giuliano (1950):** casa dell'avvocato Gregorio De Maria; uccisione «nel sonno».
- [ ] **Grecia (1968), lotto successivo:** nessun atto nomina Graziani o Giannettini fra i partecipanti. Passi già trovati: elaborato Bertoni, Bielli e altri (Doc. XXIII n. 64, vol. I, tomo II), p. 213, indica come guide Rauti, Delle Chiaie e Facchinetti; Delle Chiaie nega di esserci andato e mostra la lista d'imbarco (Commissione Stragi, vol. II, tomo II, p. 455 del PDF); ordinanza Salvini, p. 231, nomina Merlino, Tilgher e Guido Paglia. Da verificare anche fine del viaggio il 21 aprile, Oltremare tra gli organizzatori (agenzia di Giorgio Torchia: tomo IV, p. 122), piano Prometheus «della NATO», contatti di Plevris con Ordine Nuovo. La cronologia Strano parla di 52 partecipanti e di un viaggio nato dalla collaborazione tra SID e KYP.
- [ ] **Elezioni del 1948:** direttive NSC 4-A e NSC 1/3. Il sito del Ministero dell'Interno blocca la lettura automatica.
- [ ] **OSS (1945):** reti di Angleton; data del 18 settembre 1947 per la CIA.
- [ ] **Carnevale (1955):** Francesca Serio «prima donna» parte civile in un processo di mafia; il cognome dell'avvocato è «Sorgi» per Wikipedia e «Sorci» negli atti del convegno.
- [ ] **CPM (1969):** confluenza del «Superclan» in Hyperion «nel 1977» (Wikipedia data al 1977 la scuola, non la confluenza).

Affermazioni del lotto 4 senza riscontro nelle fonti aperte, lasciate com'erano:

- [ ] **Hotel delle Palme (1957), lotto successivo:** Trafficante, Badalamenti e Buscetta all'hotel non sono attestati. Wikipedia elenca altri nomi e dà Greco solo come presenza sospetta. Elenchi ufficiali: relazione Carraro, pp. 249, 329 e 466; Antimafia XIII leg., Doc. XXIII n. 50, pp. 19-20 (dove Buscetta colloca l'incontro al ristorante Spanò e nega che si parlasse di droga); Antimafia XIV leg., tomo II, p. 501.
- [ ] **Boris Giuliano (1979), lotto successivo:** il covo è in via Pecori Giraldi n. 56 per l'Antimafia (XIV leg., Doc. XXIII n. 16, tomo II, pp. 684-685); via Marchese Ugo non compare in nessun PDF. Sulle banche di Sindona: relazione Matteoli-Florino, p. 47. Da verificare Quantico (Wikipedia dice «FBI National Academy») e le raffinerie di Carini.
- [ ] **Demagnetize (1952):** missione di William Colby a Roma nel 1953; impegno del generale Broccoli del 14 maggio 1952 (cronologia Strano, non riletta); «Paix et Liberté» come modello.
- [ ] **Golpe Borghese (1970):** circa 180 mitra MAB 38 sottratti (Wikipedia non dà il numero).
- [ ] **Verbano (1980):** contenuto dell'archivio (Wikipedia parla di circa 900 nomi di attivisti di estrema destra, non di trafficanti d'armi né della Banda della Magliana); rientro da scuola.
- [ ] **Porzûs (1945):** «Gruppi Tricoloristi» solo nella cronologia Strano del 1945, assenti in tutti i PDF: tolti dal titolo e attribuiti nel testo. Le sentenze di Lucca (1952), Firenze (1954), Cassazione (1957) e Perugia (1960) sono note solo da Wikipedia: servono gli atti. Vittime: 17 per Wikipedia, 19 per la cronologia Strano.
- [ ] **Italia nel 1942:** nascita nel 1942 del Partito d'Azione e della DC.

### Registro delle fonti: che cosa manca e dove si trova (aggiornato al 21 dicembre 2026)

Si aggiorna **alla fine di ogni lotto**: regola in `.agents/rules/historiographical_and_repo_rules.md`, sezione 4.

#### File ufficiali rimasti sul web

- **Disponibili, ma non controllabili in automatico.** Il sito respinge i programmi: il link si apre solo con un browser, a volte molto lentamente. Non sono link rotti.
  - Senato, relazione di maggioranza sulla «Legge Truffa», n. 2782-A, 5 marzo 1953 (citata p. 16): `https://www.senato.it/service/PDF/PDFServer/DF/366872.pdf`. Aperta con il browser il 28 dicembre 2026. Pesa 144 MB, oltre il limite di GitHub (100 MB), quindi non si può salvare in `Documents/`. Il vecchio indirizzo su `www.parlamento.it` dà errore 404.
- **Non controllabili in automatico, da confermare con un browser** (dopo l'apertura, spostarli nell'elenco qui sopra con la data):
  - Quirinale, Statuto Albertino: `https://www.quirinale.it/allegati_statici/costituzione/Statutoalbertino.pdf`
  - Quirinale, archivio storico, Scalfaro: `https://archivio.quirinale.it/aspr/presidente/oscar-luigi-scalfaro`
  - Senato, interrogazione n. 4-01479 (2007) sulla Uno bianca: `https://senato.it/show-doc?id=254914&leg=15&tipodoc=Sindisp`. Il 21 dicembre 2026 la pagina risultava vuota.
  - Senato, Commissione Antimafia, seduta del 9 gennaio 2013 sull'Addaura: `https://www.senato.it/show-doc?id=697248&leg=16&part=doc_dc&tipodoc=SommComm`
  - Senato, Palazzo Giustiniani: `https://www.senato.it/relazioni-con-i-cittadini/palazzi/palazzo-giustiniani/introduzione`
  - Senato, 25 aprile: `https://www.senato.it/CESUS/25aprile2026/`
  - Ministero dell'Interno, elezioni del 18 aprile 1948: `https://elezionistorico.interno.gov.it/index.php?tpel=C&dtel=18/04/1948&tpa=I&tpe=A&lev0=0&levsut0=0&es0=S&ms=S`
  - Marina degli Stati Uniti, operazione Husky: `https://allhands.navy.mil/Stories/Display-Story/Article/1840565/the-planning-of-operation-husky`
  - CIA, intervista ad Angleton del 1976: `https://www.cia.gov/readingroom/docs/BORGHESE%2C%20JUNIO%20VALERIO_0040.pdf`
- **Sentenze senza i nomi delle persone, da non salvare:**
  - Avetrana, Cassazione n. 46566/2017, su un sito giuridico privato: `https://www.giurisprudenzapenale.com/wp-content/uploads/2017/11/cass-pen-2017-46566.pdf` (pp. 2-3 e 151)
  - Erba, Cassazione n. 18064/2025, sul sito della Procura di Como: `https://procura-como.giustizia.it/resources/cms/documents/Sentenza_Cassazione__dopo_revisione_2025.pdf`
- **Atti su Ustica con dati personali di privati (indirizzi, codici fiscali, date di nascita), da non salvare**, su `https://www.stragi80.it/documenti/`: sentenza d'appello del 15 dicembre 2005 (`processo/appello/motiviappello.pdf`, scarto 2), Tribunale di Palermo del 10 settembre 2011 (`civile/palermo11.pdf`), Cassazione civile n. 1871/2013 (`civile/cassazione13.pdf`), richiesta di archiviazione del 2024 (`pm-2024/Amelio-arc01.pdf`), ordinanza del GIP del 2 ottobre 2026 (`pm-2024/revocaarchi26.pdf`).
- [ ] **Atti ufficiali in PDF citati dal web, di cui valutare la copia in `Documents/`:** Corte europea, Cestaro c. Italia (copia dell'Università di Cagliari); dossier CeSI n. 74 su Sigonella; opuscolo del Ministero dell'Interno su Barbara Rizzo; opuscolo della Protezione civile su Vermicino; Acta Apostolicae Sedis 1949; sentenza del Tribunale di Torino del 19 aprile 2011 legata a Cogne, oggi solo su `web.archive.org`: il PDF completo (211 pagine) si apre con gli indirizzi `web/2022id_/` e `web/2018id_/`, mentre quello precedente (`web/2020/`) rispondeva a volte con una pagina di errore. Il sito risponde in modo discontinuo.
- **Peso di `Documents/`:** circa 524 MB. I file oltre 50 MB, per cui GitHub dà un avviso, sono la relazione Alessi (89 MB) e la relazione conclusiva Sindona (58 MB).

#### Discordanze tra fonti

La regola è riportare entrambe le versioni se il punto è fondamentale. Erano già nelle schede: morti del luglio 1948 (16 per De Gasperi, 15 per la cronologia della Camera), feriti di Italicus, Rapido 904 e Georgofili, distanza dello sparo a Ilaria Alpi, riapertura del caso Impastato, mandanti dell'attentato al Papa secondo i due documenti della Commissione Mitrokhin, riconoscimento inglese del Grande Oriente (1972 o 1982).

- [ ] **Limiti di quel controllo:** restano fuori le 5 scansioni senza testo e le schede per cui in `Documents/` c'è un solo atto. Date e numeri sono stati confrontati ovunque; le spiegazioni opposte (cause, autori) solo dove una lettura mirata le ha fatte emergere. Da riprendere a ogni lotto.
- [ ] **Gioia Tauro (1970):** servono la sentenza del giudice istruttore di Palmi che proscioglie i ferrovieri (30 maggio 1974, solo Wikipedia) e quella della Corte d'assise di Palmi del 27 febbraio 2001 (oggi solo su Wikipedia, come il proscioglimento dei mandanti e l'esito per Lauro: reato prescritto nel 2006), per sciogliere bilancio e causa.
- [ ] **Via Palestro (1993):** i sei morti della cronologia della Camera sono isolati; sentenza di Firenze e Antimafia ne contano cinque.
- [ ] **Ambrosoli (1979):** serve la sentenza della Corte d'assise di Milano del 1986 per la data. L'Antimafia (XIV leg., Doc. XXIII n. 16, tomo II, p. 878) scrive 14 luglio.
- [ ] **Bologna (1980):** l'esito dell'indagine della Procura sulla pista Kram non è negli atti in `Documents/`.
- [ ] **Ustica, inchiesta in corso:** il GIP di Roma ha restituito gli atti al pubblico ministero il 2 ottobre 2026. Ricontrollare l'esito. Le sentenze d'appello di Palermo del 2015 e del 2019 e quella di Cassazione del 2018 su Itavia sono note solo dalla cronologia di stragi80.it.

Differenze di dettaglio. Dal 27 dicembre 2026 vanno riportate anche queste nelle schede, in una frase breve; quelle senza spunta sono da fare:

- [ ] **Elenchi P2:** 962 nomi per la relazione Anselmi; la relazione Teodori, p. 185, distingue 945 iscritti, 17 affiliandi e 18 sospesi. In un dibattito parlamentare si parla di 953 nomi.
- [ ] **Liggio:** la cronologia della Camera data l'ergastolo di Bari al 23 dicembre 1970, in contumacia; la scheda non lo dice.
- [ ] **Schedature FIAT:** 354.077 schede e sequestro del 5 agosto 1971 per lo studio dell'Università di Torino; Wikipedia scrive 345.000 e settembre 1970. La scheda segue lo studio.
- [ ] **Neutralità del 1914:** 2 agosto per la cronologia della Camera, 3 agosto per la voce Treccani su Salandra.
- [ ] **Sentenza Blair (Bolzaneto):** la sintesi della Camera la data 26 ottobre 2016, il Quaderno n. 14 della stessa Camera 26 ottobre 2017 (data giusta: refuso della prima).

- [ ] **Battipaglia (1969):** la cronologia della Camera parla della chiusura del solo tabacchificio, Wikipedia anche dello zuccherificio; la scheda segue la seconda.
- [ ] **Relazione Alessi:** comunicata alle Camere il 15 dicembre 1970 (frontespizio), stampata nel 1971. Le citazioni «Relazione Alessi (1971)» indicano l'anno di stampa; nel racconto va usato il 1970.

- [ ] **Nucleo di Dalla Chiesa (1974):** il generale Bozzo (Commissione Stragi, vol. II, tomo II, p. 677) data la fine al luglio 1975 e la nascita al 22 o 23 maggio 1974; Wikipedia e Franceschini (Commissione Moro 2) indicano il 1976. La scheda riporta entrambe le date della fine. Serve l'ordine di scioglimento dell'Arma.
- [ ] **Notte dei fuochi (1961):** la scheda diceva «37 cariche», numero mai trovato; Wikipedia dà 47 esplosioni in una voce, 42 tralicci e 350 ordigni in un'altra. Ora dice «decine». Serve un atto ufficiale (sentenza di Milano del 1964, relazioni Boato e Bertoldi del 1992).

Refusi delle fonti, da non trattare come versioni: scioglimento di Ordine Nuovo al 17 novembre 1973 (cronologia della Camera), cioè prima della condanna del 21 da cui dipende; Scaglione all'8 maggio, Lima al 13 marzo, Sigonella «in provincia di Ragusa», Brusca al 21 maggio (cronologia della Camera o atti vari); Questura di Milano al 7 maggio 1973 (documento del centrosinistra Mitrokhin, p. 226).

- [ ] **Rosa dei Venti (1973):** la cronologia della Camera data i primi arresti al 9 novembre; i mandati di cattura del 12, che danno la data alla scheda, vengono solo da Wikipedia. Serve un atto del Tribunale di Padova.
- [ ] **Buscetta (1984):** l'inizio della collaborazione il 16 luglio è solo su Wikipedia; il primo verbale trovato negli atti è del 21 luglio.

#### Emerso nella Fase 2: affermazioni senza riscontro ufficiale, lasciate nelle schede

- [ ] **Livatino (1990):** speronamento dell'auto, origine di «giudice ragazzino», 13 anni a Benvenuto secondo altre ricostruzioni: solo Wikipedia.
- [ ] **Alpi e Hrovatin (1994):** 26 anni a Hassan e quasi 17 di detenzione, solo Wikipedia; formula «per non aver commesso il fatto» (Perugia, 2016), solo stampa; nome del GIP Fanelli e parti mancanti nei nastri di Bosaso, senza riscontro. Servono la sentenza di revisione e le relazioni delle Commissioni rifiuti XVI e XVII. L'espressione «depistaggio di ampia portata», tolta dalla scheda, si trova solo sulla stampa. La relazione di maggioranza è ora in `Documents/` ma è una scansione: vanno lette le conclusioni.
- [ ] **Impastato (1978):** condanne del 2001 e 2002, solo Wikipedia.
- [ ] **Togliatti (1948):** pene di Pallante, solo Wikipedia (servono le sentenze della Corte d'assise e d'appello di Roma); 30 morti e 800 feriti, solo «Il Sole 24 Ore»; elenco delle città con vittime.
- [ ] **Rosa dei Venti (1973):** scoperta a La Spezia tramite Porta Casucci, arresto di Spiazzi, assoluzione di Miceli (1978) e formula del 1984: solo Wikipedia. Servono le sentenze di Roma del 1978 e del 1984.
- [ ] **Pilastro (1991):** arresto dei Santagata nel 1992 e ferimento di Roberto Savi nello scontro a fuoco, solo Wikipedia (la ferita di quella sera è anche nell'ordinanza del 24 gennaio 1995); armi usate, solo la mappa del Comune di Bologna, che è dinamica e va riletta con un browser. Servono la sentenza di assoluzione dei Santagata e quelle definitive sui Savi.
- [ ] **Attentato al Papa (1981):** evasione dal carcere turco e omicidio İpekçi, da riscontrare negli atti. Le sentenze del 1981, 1986, 1987, 1988 e 1998 sono nell'archivio della Commissione Mitrokhin (doc. 189.1, 189.2, 190, 191 e 206).
- [ ] **Prodi II (2007):** posizione dell'Italia dei Valori sull'indulto e missione in Afghanistan nel voto del 21 febbraio: da riscontrare nei resoconti del Senato.

- [ ] **Battipaglia (1969):** numero dei feriti, seconda fabbrica, municipio incendiato e accordo finale, solo Wikipedia. Servono i resoconti della Camera dell'aprile 1969.
- [ ] **Inchiesta Beolchini (1967):** la stima di 157.000 fascicoli è solo su Wikipedia; nel testo della relazione Alessi si trovano «150 mila» in un articolo riportato a p. 806 e «35 mila» eliminati per ordine di Tremelloni a p. 348. Serve la relazione Beolchini.
- [ ] **Ambrosoli (1979):** dinamica del delitto, condanna di Sindona del 18 marzo 1986, minacce telefoniche e firma prevista per il 12 luglio, solo Wikipedia. Serve la sentenza della Corte d'assise di Milano.
- [ ] **Achille Lauro (1985):** condanne del Tribunale di Genova (11 luglio 1986, confermate in appello il 23 maggio 1987) e colloquio tra Craxi e Reagan, solo Wikipedia. Servono le sentenze di Genova.
- [ ] **Cogne (2002):** arresto, scarcerazione, tesi dell'accusa e della difesa e fine della pena nel 2018, solo Wikipedia.
- [ ] **Garlasco (2007):** gradi di giudizio dal 2009 al 2014 e motivi dell'annullamento, solo Wikipedia: cercare la Cassazione del 2013 e del 2015.

- [ ] **Piano Solo (1964):** contributo dell'ufficio REI alle liste degli arresti, senza riscontro e tolto dalla scheda (per la relazione Alessi, p. 1190, le liste vengono dalle rubriche del SIFAR); pressioni sui socialisti, solo inchiesta de «L'Espresso» riferita da Wikipedia; morti di Rocca e Manes, solo Wikipedia.
- [ ] **Notte dei fuochi (1961):** processo di Milano, morte di Postal, stragi di Malga Sasso e Cima Vallona, sentenza di Firenze e assoluzioni in Austria, solo Wikipedia. Per Malga Sasso una parte degli storici parla di incidente e lo storico Speckner nega la responsabilità del BAS per Cima Vallona: valutare se dirlo nella scheda.
- [ ] **Nucleo di Dalla Chiesa (1974):** scontro della cascina Spiotta, solo Wikipedia, che riferisce anche la condanna in primo grado di Lauro Azzolini a 6 anni (Alessandria, luglio 2026): cercare la sentenza.
- [ ] **Verbano (1980):** dinamica, archivio e istruttoria del 1989, solo Wikipedia. Richiesta di archiviazione, rifiuto del giudice e perizie (2020-2021), solo Sky TG24 ed Ecoseven: l'esito non è stato trovato. Tolte la Banda della Magliana dal titolo e la categoria `mafia`, su decisione dell'utente: nessuna fonte aperta collega l'archivio alla banda.
- [ ] **Operazione Underworld (1942):** ruolo di Lansky, solo Wikipedia e monografie non lette.
- [ ] **Trattativa (1992):** «papello» e rapporto del 1993 sugli ufficiali del SISMI, solo Wikipedia. La Cassazione in `Documents/` è una scansione senza testo, letta a vista alle pp. 2-9 e 90-93.

- [ ] **Schedature FIAT (1971):** nome Ceresa e data del 24 settembre 1970, senza riscontro nelle fonti aperte. Serve Guidetti Serra, «Le schedature Fiat» (1984).
- [ ] **G8 (2001):** 82 feriti e 63 ricoverati alla Diaz, stima di trecentomila manifestanti, solo Wikipedia; nomi dei dirigenti condannati e totale di 25, solo «Il Fatto Quotidiano». La Cassazione n. 38085/2012 non è in `Documents/`.

- [ ] **Brink's e Chichiarelli (1984):** sequestro della guardia giurata con la famiglia, legame del deposito con le banche di Sindona, catene, chiavi e schede lasciate sul posto, quartiere Talenti, solo Wikipedia (l'Antimafia, p. 884, riporta la definizione «banca sindoniana» come parole della rivendicazione). Data del borsello sul taxi: 14 aprile 1979 per l'Antimafia (p. 884), 21 marzo nell'audizione Macchia e su Wikipedia; la scheda scrive solo «1979». Tolta la frase sui «messaggi ricattatori» allo Stato: gli atti parlano di «oscuri messaggi» (elaborati 2001, p. 70).
- [ ] **Italicus (1974):** ora, carrozza, composizione dell'ordigno, gesto di Sirotti e testo del volantino di Ordine Nero, solo Wikipedia; Moro fatto scendere dal treno, solo racconto della figlia Maria Fida riferito da Wikipedia.
- [ ] **Accordi SIFAR-CIA (1956):** la firma di De Lorenzo non risulta dagli atti letti; la relazione su Gladio (p. 16) parla di approvazione comunicata da un rappresentante del SIFAR. La scheda dice che l'accordo è concluso dal servizio da lui diretto.
- [ ] **Rapporto Pike (1976):** identificazione di Miceli da parte del «New York Times», solo Wikipedia. Le cifre vengono da una trascrizione del rapporto con i nomi cancellati; l'introduzione dell'edizione parla di 75 milioni dal 1948, compresi i 10 del 1972. Cercare la copia del Congresso.
- [ ] **Spedizione dei Mille (1860-61):** partenza il 4 maggio per Treccani, notte tra il 5 e il 6 nella scheda. Garibaldi Gran Maestro nel 1864: eletto dall'assemblea di Firenze (21-24 maggio) per il sito del Grande Oriente, già a capo del Supremo Consiglio di Palermo per Treccani. Luogo dell'incontro con il re (Teano o Vairano), solo Wikipedia.

#### Altre lacune segnalate in passato e mai annotate

Ricavate dai resoconti del 19 e 20 dicembre 2026: prima di lavorarci, controllare se la scheda è già stata aggiornata.

- [ ] **Libri citati ma non letti**, di cui servono le pagine: Di Bernardo (tolto dalla scheda Gigliotti, ancora nella scheda del riconoscimento inglese del 1972), Campbell, Newark, Scarpellini, Calia-Oddo.
- [ ] **Operazione Underworld:** fondo Dewey dell'Università di Rochester, non raggiunto.
- [ ] **Borghese (1949):** giorno della condanna, 12 o 17 febbraio secondo le fonti.
- [ ] **Ferraro (1995):** particolari del ritrovamento e delle indagini, in gran parte da Strano Network e Wikipedia.
- [ ] **Chichiarelli (1984):** data esatta dell'omicidio: 28 settembre per la Commissione Stragi (elaborato De Luca, p. 189) e l'Antimafia (p. 885), 27 per Strano Network. Serve la sentenza della Corte d'assise di Perugia sul delitto Pecorelli.
- [ ] **Seconda guerra di mafia:** stima di 400-1.000 morti senza fonte ufficiale.
- [ ] **Testi integrali mai trovati:** sentenze su Pizzolungo (Galatolo, 2023), Rostagno (2020), Ruby (n. 22526/2015); decisione del GIP su Alpi del 4 ottobre 2019.

#### Documenti già in `Documents/` e non ancora sfruttati

- Sentenza di Palermo sui delitti politici (1995), parti 2-5: utile per Mattarella, La Torre, Reina e per la struttura di Cosa nostra.
- Sentenza-ordinanza Priore su Ustica, capi 2-6, titoli 2a e 2b, posizioni singole: MiG di Castelsilano, inquinamenti, morti sospette, contesto internazionale.
- Relazione di minoranza Teodori sulla P2, pp. 28-30: Rosa dei Venti, testimonianza di Spiazzi e «organismo segretissimo» del SID ammesso da Miceli (interrogatorio del 14 dicembre 1977).
- Elaborato Bertoni, Bielli e altri, pp. 181-184: struttura di sicurezza legata alla NATO e fine dell'inchiesta padovana.

### Don Giovanni Masia, Cossiga e il dossettismo (ricerca del 23 dicembre 2026, nessuna scheda modificata)

Monsignor Giovanni Masia (1897-1993), parroco di San Giuseppe a Sassari dal 1936 alla morte. L'archivio non lo nomina, e non nomina nemmeno Dossetti; Cossiga compare una sola volta (scheda Livatino).

**Che cosa è attestato**

- Formatore di una generazione di giovani cattolici sassaresi, con don Enea Selis: [recensione SISSCO](http://www.sissco.it/recensione-annale/guido-rombi-chiesa-e-societa-a-sassari-dal-1931-al-1961-lepiscopato-di-arcangelo-mazzotti-2000/) del libro di Guido Rombi, «Chiesa e società a Sassari dal 1931 al 1961» (Vita e Pensiero). È la fonte più solida su di lui.
- Confessore di Cossiga: [La Nuova Sardegna, 18 agosto 2010](https://www.lanuovasardegna.it/regione/2010/08/18/news/cossiga-funerali-nella-sua-parrocchia-di-san-giuseppe-1.3326404). Confessore anche di Antonio Segni: solo [Sassari Notizie, 2013, copia archiviata](http://web.archive.org/web/20131216205011/http://www.sassarinotizie.com/articolo-20917-la_citta_ricorda_mons_masia_fu_il_parroco_di_segni_e_cossiga.aspx).
- Più tardi Cossiga ha un confessore rosminiano e dal 1992 monsignor Vincenzo Paglia: [intervista a Paglia](https://www.rossoporpora.org/rubriche/interviste-a-personalita/55-morto-cossiga-lo-ricordano-i-vescovi-meloni-e-paglia.html). Non scrivere che Masia lo confessa durante la presidenza.
- Dossettiano è Cossiga: nel 1947 è nel gruppo sassarese che sostiene «Cronache sociali» ([Treccani, Cossiga](https://www.treccani.it/enciclopedia/francesco-cossiga_(Dizionario-Biografico)/)); lo conferma lui stesso in una lettera al «Corriere della sera» del 22 giugno 2006, citata alla nota 120 del [saggio Treccani sul dossettismo](https://www.treccani.it/enciclopedia/il-dossettismo-dinamismi-prospettive-e-damnatio-memoriae-di-un-esperienza-politica-e-culturale_(Cristiani-d'Italia)/).

**Da verificare**

- [ ] Nessuna fonte aperta dice che Masia sia dossettiano o che abbia trasmesso il dossettismo ai suoi parrocchiani. Cercare in Rombi (Cossiga e il dossettismo a p. 294, secondo la nota 120) e in F. Obinu, «Li chiamavano i Giovani turchi» (1996).
- [ ] Confessione di Segni: serve una fonte diversa dall'annuncio del convegno del 2013. Il documentario Rai di Gianni Garrucciu (1987) contiene un'intervista a Cossiga.

**Schede in cui inserire le informazioni, in ordine di priorità**

- [ ] **18 aprile 1948:** Cossiga racconta che in Sardegna il suo gruppo era armato, con armi e bombe a mano fornite anche da forze dell'ordine e Carabinieri (elaborato Bertoni, Bielli e altri, `CommissioneStragi-XIII-Doc23n64-Vol1-TomoII.pdf`, p. 80, che cita l'audizione del 6 novembre 1997, p. 1130). Qui può stare la sua formazione nella parrocchia di Masia, senza collegare il parroco alle armi.
- [ ] **NATO (1949):** Dossetti vota contro nei gruppi parlamentari a marzo e a favore in aula ([Treccani, Dossetti](https://www.treccani.it/enciclopedia/giuseppe-dossetti_(Dizionario-Biografico)/)). La scheda parla solo dell'opposizione di PCI e PSI.
- [ ] **Quarto governo De Gasperi (1947):** «Cronache sociali» nasce il 5 maggio 1947 e Dossetti commenta la fine del tripartito (stessa voce).
- [ ] **Gladio (1990):** Cossiga, da sottosegretario alla Difesa, sovrintende a Gladio (Treccani, Cossiga). La scheda non lo nomina.
- [ ] **Moro (1978):** manca Cossiga, ministro dell'Interno che si dimette dopo il ritrovamento del corpo (Treccani, Cossiga).
- [ ] Eventuale scheda nuova: i «giovani turchi» di Cossiga conquistano la DC di Sassari (marzo 1956 per Treccani, 1956 anche per la recensione SISSCO; marzo 1957 per [A. Mattone, Università di Sassari](https://iris.uniss.it/retrieve/e1dc1a2d-04a6-1507-e053-3a05fe0ac7a3/Mattone_A_Francesco__Cossiga_e_Universit%c3%a0.pdf)). Sarebbe la sede naturale per Masia e dossettismo insieme.

### Fonti dell'archivio: cosa resta da verificare (aggiornato al 21 dicembre 2026)

**Obiettivo:** ogni fatto poggia su un atto o un archivio ufficiale. La stampa privata resta solo dove non c'è altro, attribuita nel testo. Procedimento e regole sono in `.agents/skills/democr_history/SKILL.md`, sezione «Fonti».

#### A che punto siamo

- Revisione del 20 dicembre 2026: le pagine citate sono state confrontate in automatico con il testo dei PDF (nomi e numeri della frase), aprendo quelle sospette. Restano da controllare a occhio le circa 25 citazioni di scansioni senza testo leggibile: Rapporto Nester, Maxiprocesso, Capaci e via D'Amelio, stragi del 1993 (Cassazione e stralcio di Firenze), due atti del Comitato processi in tv.
- Tre schede hanno solo fonti enciclopediche: Memorandum di Londra (1954), Commissione interprovinciale (1975), Semerari (1982).
- 209 eventi, 97 documenti in `Documents/`, compresi gli atti ufficiali in PDF che prima erano citati dal web. Restano sul web quelli che il sito non lascia scaricare (Quirinale, due pagine del Senato), la relazione sulla «Legge Truffa» (144 MB, oltre il limite di GitHub) e la sentenza su Erba (chiede di omettere le generalità). Ultimi controlli: 0 errori di forma, 0 link rotti. Alcuni indirizzi non sono verificabili in automatico: Quirinale, Marina degli Stati Uniti e le sentenze su `italgiure.giustizia.it`, aperte e lette a mano (il sito non invia la catena completa dei certificati).
- Priorità 1, 2, 3 e 4 esaminate tutte. Le voci senza spunta sono quelle in cui manca ancora un atto ufficiale: accanto è scritto dove si è già cercato. Le schede corrispondenti si chiudono con un capoverso «Documentazione mancante»: quando si trova l'atto, aggiornare la scheda e togliere il capoverso.
- 8 schede citano ancora giornali, agenzie o siti giuridici privati, quasi sempre accanto a fonti ufficiali: Togliatti, Graziani, Baracca, Rostagno (solo per il 2014), Diaz, Cogne, Avetrana e Banca Rasini (testo della Cassazione del 2014).
- I workflow di `.github/workflows/` non sono mai stati visti girare su GitHub: controllare la scheda Actions dopo il primo push.

#### Priorità 1: fatti senza un atto ufficiale

- [ ] **Anarchici della Baracca (1970):** nessun atto oltre all'elaborato De Luca. Cercato in rete tra gli atti delle Commissioni stragi e Antimafia: servono le carte della Procura o dell'Archivio di Stato di Frosinone.

#### Priorità 2: stampa o blog da sostituire

- [ ] Casi di cronaca: chiusi Erba (Cassazione n. 18064/2025), Garlasco e Yara. Per Cogne i 30 anni del primo grado e la condanna irrevocabile sono in una sentenza del Tribunale di Torino (pp. 4, 9 e 136), ma i sedici anni solo su un sito giuridico privato. Per Avetrana la Cassazione n. 46566/2017 conferma ergastoli e pene, ma con le sole iniziali e su un sito giuridico privato; la n. 10425/2022 nomina solo Sabrina Misseri. Cercare le copie ufficiali

#### Priorità 4: schede con la sola Treccani come fonte istituzionale

- [ ] **Oro di Dongo (1945):** cattura e fucilazione sono nella cronologia della Camera. L'oro, gli omicidi e il processo di Padova del 1957 poggiano solo su Wikipedia e stampa: servono gli atti della Corte d'assise di Padova o gli Archivi di Stato di Como e Padova. Nessun PDF in `Documents/` tratta il caso. Punti aperti sulle vittime:
  - **Giuseppe Frangi:** ucciso a Dongo nella notte del 5 maggio 1945 per *Il Giorno* (3 giugno 2009); Wikipedia (voce Canali) dice invece che il corpo è ritrovato il 5 luglio.
  - **Anna Maria e Michele Bianchi:** il corpo di lei riemerge il 4 luglio (*Il Giornale*, 29 marzo 2007) o il 5 (Wikipedia); il padre è ucciso la notte successiva (Wikipedia) o scompare il 6 e riaffiora il 12 (*Il Giornale*). Che Michele chiedesse conto della morte della figlia compare solo in siti locali poco affidabili: non è nella scheda.
  - **Gaetano Melker:** omicidio e trasporto del tesoro solo nell'articolo di Renzo Martinelli su *Il Giornale* e in siti che lo riprendono. Da non confondere con Carletto Maderna, l'autista che portò le valigie da Dongo a Como (*Tempi*, 24 aprile 2015), che non risulta ucciso.
  - **Giudice popolare morto nel 1957:** la scheda lo chiama Gino Marcon, un sito locale Silvio Andrighetti; per Wikipedia si suicidò. Nome da verificare.
  - **Da consultare:** Cassazione, 11 agosto 1947 (competenza sul «tesoro»), riprodotta da [Massime dal Passato](https://massimedalpassato.it/70-loro-di-dongo-1947/); Giannantoni, *«Gianna» e «Neri»* (Mursia, 1992).
- [ ] **Mario Chiesa (1992):** la Camera conferma il rinvio a giudizio del 17 giugno 1992. Importo della tangente e ruolo di Luca Magni senza atto ufficiale.
- [ ] **Banca Rasini e Fininvest:** la transazione del 2007 fra Giuffrida e Mediaset e i 113 miliardi vengono solo da Wikipedia. La decisione della Cassazione dell'ottobre 2025 su Dell'Utri è nota dalla stampa, il testo non è su SentenzeWeb. Serve la sentenza del Tribunale di Palermo dell'11 dicembre 2004.
- [ ] **«La Fenice» (rinvio a giudizio del 1995):** l'esito del processo a Rognoni e Azzi per associazione sovversiva e banda armata non è stato trovato in rete. Cercare presso la Corte d'assise o l'Archivio di Stato di Milano. Anche i 13 anni inflitti ad Azzi in appello vengono solo dall'Archivio Flamigni: serve la sentenza di Genova del 27 ottobre 1977.

#### Dove cercare

- **Cronologie della Camera:** `https://storia.camera.it/cronologia/leg-repubblica-X/elenco`, cambiando il numero romano della legislatura. Per il 1943-1945: `leg-transizione-ricostituzione`.
- **Commissione stragi, XIII legislatura:** `https://leg13.camera.it/_dati/leg13/lavori/doc/xxiii/`
- **Vittime di terrorismo e mafia:** `https://memoria.cultura.gov.it/la-storia`
- **Cronologia dell'Antimafia:** `https://leg15.camera.it/_bicamerali/leg15/commbicantimafia/cronologiamafieantimafia/schedabase.asp`
- **Sentenze della Cassazione degli ultimi cinque anni:** `https://www.italgiure.giustizia.it/sncass/`
- **PDF del Senato:** se `senato.it` non risponde, provare lo stesso numero su `https://www.parlamento.it/service/PDF/PDFServer/BGT/<numero>.pdf`
- **Accessi difficili:** `memoria.cultura.gov.it`, `storia.camera.it` e molte pagine di `senato.it` vanno aperte con un browser. `csm.it` chiede un captcha. `dati.camera.it` annunciava manutenzione fino al 25 gennaio 2027. Alcuni PDF del Senato sono scansioni senza testo.

#### Come riprendere

1. Leggere `SKILL.md`, poi scegliere una voce senza spunta.
2. Aprire e leggere la fonte prima di scrivere. Citare pagina o indirizzo specifico, nel testo e in `fonti`.
3. Togliere l'articolo di giornale solo se la nuova fonte copre lo stesso fatto.
4. Eseguire i controlli:
   ```bash
   python3 .agents/skills/democr_history/scripts/validate_archive.py --require-nel-mondo
   python3 .agents/skills/democr_history/scripts/check_links.py
   ```
5. Spuntare la voce e spostarla nello «Storico» in fondo al file. Se la ricerca non dà risultati, annotare dove si è cercato.

Richiesta da dare all'assistente: «Riprendi la verifica delle fonti da `Implementazioni Future.md`, partendo dalle voci senza spunta».

---

## Storico: lavori conclusi

Restano come memoria di ciò che è stato fatto e di dove si è cercato. Per i lavori da fare vale solo quello che sta sopra.

### Licenze e diritti sui documenti

- [x] **Atti del Convegno di Palermo (2022):** il 28 dicembre 2026 il PDF, con «© Tutti i diritti riservati», è stato sostituito dal link alla copia ufficiale del Ministero della Difesa (https://www.difesa.it/assets/allegati/36020/rgm_3_2022_supp.pdf). Testo e numeri di pagina coincidono in tutte le 53 pagine. Se il link si interrompe, una copia identica al nostro PDF è sul sito del Centro Pio La Torre: https://www.piolatorre.it/public/documenti/4330112022095438.pdf

### Gioco «Passo falso»

- [x] **Primo lotto (26 dicembre 2026):** MSI 1946, PSLI 1947, Peteano 1972, Mattarella 1980, via Carini 1982, Chinnici 1983, PDS 1991, Capaci 1992.
- [x] **Secondo lotto (26 dicembre 2026):** Partito Popolare 1919, Ambrosoli 1979, Livatino 1990; nuovo tipo «scoperta» con schedature FIAT 1971, Aurisina 1972, elenchi P2 1981, Gladio 1990, archivio di circonvallazione Appia 1996.
- [x] **Terzo lotto (27 dicembre 2026):** Avanguardia Nazionale Giovanile 1960, Questura di Milano 1973, Pecorelli 1979, Bologna 1980, La Torre 1982; nuovo tipo «fuga» con Mussolini 1943, Roatta 1945 e Borghese 1945.
- [x] **Quarto lotto (27 dicembre 2026):** nuovo tipo «cattura» con Mussolini 1943 e 1945, Liggio 1974, Mario Chiesa 1992, Riina 1993 e Brusca 1996; fuga del re 1943; Pizzolungo 1985.
- [x] **Quinto lotto (27 dicembre 2026):** Ciaculli 1963; evasione di Curcio 1975 (collegata alla scheda sul Nucleo antiterrorismo del 1974); nuovo tipo «sequestro» con De Mauro 1970, Moro 1978 e Cirillo 1981; nuovo tipo «fallito» con il treno Torino-Roma 1973, l'Addaura 1989 e via Fauro 1993.
- [x] **Sesto lotto (27 dicembre 2026):** Togliatti 1948, Ordine Nuovo 1956, Rosa dei Venti 1973, Piazza della Loggia 1974, Occorsio 1976, cattura di Ağca 1981, Rapido 904 1984, Giuseppe Graviano 1994.
- [x] **Settimo lotto (27 dicembre 2026):** viale Lazio 1969, Piazza Fontana 1969, Movimento Politico Ordine Nuovo 1969, Boris Giuliano 1979, Salvo Lima 1992, via D'Amelio 1992, via dei Georgofili 1993, fondi riservati del SISDE 1993.
- [x] **Ottavo lotto (27 dicembre 2026):** Unione Democratica per la Nuova Repubblica 1964, Sossi 1974, Amato 1980, Costa 1980, Fava 1984, Rostagno 1988, Stadio Olimpico 1994, fratelli Savi 1994.
- [x] **Nono lotto (27 dicembre 2026):** via Rasella 1944, Portella della Ginestra 1947, Scaglione 1971, Calabresi 1972, via Palestro 1993, Movimento Indipendentista Siciliano 1943, Fronte Nazionale 1968, rapporto Pike 1976. Tutte su atti o testi letti direttamente, nessuna su Wikipedia.
- [x] **Decimo lotto (27 dicembre 2026):** Porzûs 1945, Canepa 1945, Carnevale 1955, Italicus 1974, Bontate 1981, Ciaccio Montalto 1983, Pilastro 1991; la rapina Brink's Securmark 1984 è nel tipo «sequestro», perché comincia con la guardia giurata presa in casa.
- [x] **Fonti di Wikipedia:** dal 27 dicembre 2026 le 26 domande che usano Wikipedia riportano anche la fonte che la voce mostra in nota.
- [x] **Rosa dei Venti, a chi vanno i documenti:** scheda corretta il 27 dicembre 2026. La consegna alla polizia segue l'elaborato Bertoni, Bielli e altri (Commissione Stragi, 2000, pp. 177 e 180); la borsa affidata prima a un sacerdote resta come altra ricostruzione. Quest'ultima viene da Wikipedia, che cita una cronologia del «Corriere della Sera» del 14 gennaio 1974, non consultata.
- [x] **Viale Lazio, divise del commando:** da poliziotti per la relazione della Commissione antimafia sul caso Impastato (Doc. XXIII n. 50, p. 28), da finanzieri per Wikipedia. Il gioco dice «travestiti da agenti» e spiega la differenza. Serve una sentenza. **Riportata nella scheda il 27 dicembre 2026.**
- [x] **Scheda Liggio:** corretta il 27 dicembre 2026. La p. 581 resta alla relazione La Torre-Terranova ed è riferita alla latitanza finita nel 1964; la p. 995 è attribuita al senatore Pisanò.
- [x] **Scheda La Torre:** dinamica aggiunta dalla sentenza del 12 aprile 1995 (parte 1, pp. 22-24).
- [x] **Bologna, feriti:** la scheda riporta entrambe le cifre: «oltre centocinquanta» (Cassazione, sentenza n. 21 del 1995, p. 3, letta sull'immagine) e 200 (cronologia redazionale della Camera, 2 agosto 1980). La formula precedente, «oltre 200», non è stata trovata in un atto ufficiale.
- [x] **Scheda Mattarella corretta il 26 dicembre 2026** secondo la sentenza della Corte d'assise di Palermo del 12 aprile 1995 (parte 1, pp. 17-19; parte 5, p. 358): Mattarella è già al volante, sta andando a messa e il killer usa due rivoltelle. Tolti dalla sintesi «i figli»: la sentenza nomina moglie, suocera e il figlio Bernardo, rimasto a chiudere il garage; la figlia Maria in auto è solo in Wikipedia.

### Schede nuove su Sossi e sullo Stadio Olimpico (27 dicembre 2026)

- [x] Aggiunte le schede sul sequestro di Mario Sossi (18 aprile 1974) e sul fallito attentato allo Stadio Olimpico (gennaio 1994).
- [x] **Passo falso:** scrivere una domanda di tipo «sequestro» per Sossi e una di tipo «fallito» per lo Stadio Olimpico.
- [x] **Stadio Olimpico, giorno dell'attentato:** la scheda è ora datata 23 gennaio 1994, secondo la sentenza Tagliavia (Firenze, 5 ottobre 2011, pp. 176-178) e la Cassazione n. 8929/15 (p. 4), e racconta anche il 4-9 gennaio (Firenze 1998), il 31 ottobre 1993 (Vigna, 2002) e la partita diversa indicata dalla deputata Garavini.
- [x] **Scheda sull'arresto dei Graviano:** corretti luogo e autori dell'arresto e aggiunte le fonti. Tolti perché non trovati in nessuna fonte: ristorante «Giannino» all'Ortica, arresto a opera di Polizia e ROS, coordinamento delle Procure di Palermo e Firenze, effetto sulla credibilità internazionale dell'Italia.

### Schede più chiare

- [x] Guida di scrittura e `check_style.py`.
- [x] Tutte le schede hanno sintesi e capoversi (lotti 1-10, più la revisione di *Oro di Dongo*, *Baracca* e *Mani Pulite* e la divisione di *Nico Azzi* / *Antonio Marino*). I lotti 5-10 cambiano solo la forma: stessi fatti, citazioni, pagine, cautele e fonti; nessun link aggiunto. Unica scheda in un solo capoverso: scioglimento della massoneria (1925), che ha tre frasi.
- [x] Divise le schede che univano eventi distinti: Feltrinelli e Peteano (1972)
- [x] Le altre dieci schede dell'elenco: diventate venti. Impastato resta nella scheda del 1978
- [x] Gli otto casi dubbi (1946, 1947, 1949, 1955, 1968, due del 1974, 1982): diventati diciassette. I reparti Celere non hanno un evento databile proprio e sono passati nella scheda di Modena (1950)
- [x] **1915:** «parecchio» di Giolitti (lettera del 24 gennaio 1915, voce Treccani; nell'originale «molto») e sostegno del Grande Oriente all'intervento (sito del Grande Oriente; Novarino, Università di Torino, pp. 226-233) verificati e citati.
- [x] **Gioia Tauro (1970):** tolti i «trecento metri», mai trovati: l'elaborato Follieri, p. 79, e Wikipedia dicono circa 750.
- [x] **Priore (1999):** rogatorie internazionali citate su `SentenzaOrdinanzaPriore-Ustica-1999-Titolo1.pdf`, pp. 170-174; resta da verificare il contesto (guerra del Kosovo ed euro).
- [x] **Mattarella (1980):** formula «per non averli commessi» (art. 530 c.p.p.) verificata su `CorteAssisePalermo-DelittiPolitici-1995-Parte6.pdf`, pp. 400 e 405 e citata nella scheda.
- [x] **Pecorelli (1979):** l'accusa sui NAR è attribuita al collaboratore Maurizio Abbatino (Cassazione 2003, p. 4); aggiunto il primo grado del 24 settembre 1999. La Barbera è Michelangelo (pp. 6 e 12): «Angelo» a p. 1 e «Gioacchino» alle pp. 10 e 14 sono refusi della sentenza.
- [x] **Alto Adige (1961):** corretto il riferimento all'elaborato di Bertoni, Bielli e altri commissari (che richiama le relazioni Boato e Bertoldi del 1992).
- [x] **Calvi (1982):** corretta la formula assolutoria all'art. 530, comma 2, c.p.p. (Corte d'assise di Roma 2007, appello 2010, Cassazione 2011) con nota su documentazione mancante.
- [x] **Riconoscimento UGLE:** 1972 per la pagina del Grande Oriente, 1982 per la Relazione Anselmi (p. 11). La scheda del 1972 riporta le due date; quelle del 1944 e del 1993 non ne indicano nessuna.
- [x] **Contrada (1992):** data di morte, 12 marzo 2026, verificata (presente anche nella voce Wikipedia già in `fonti`).
- [x] **Acquisto di Palazzo Giustiniani (1911):** impostata `"data": "1911-02"`.

### Registro delle fonti: che cosa manca e dove si trova — Discordanze tra fonti

- [x] **Controllo sistematico del 21 dicembre 2026 sulle 207 schede.** Metodo: confronto automatico di date e bilanci con le cronologie della Camera (20 legislature) e con il testo dei PDF di `Documents/`, poi lettura dei passi sospetti. Aggiunte le versioni taciute in 17 schede: Palazzo Barberini, Portella, Pisciotta, accordi SIFAR-CIA, Ciaculli, piazza Fontana, Pinelli, Gioia Tauro, inchiesta sul Golpe Borghese, piazza della Loggia, Ambrosoli, Bologna (2 schede), relazione P2, Gladio 1990, via Fauro, via Palestro.
- [x] **Ustica (1980 e 1999):** aggiunti i tre gradi del processo ai generali (2004, 2005, 2007), le cause civili e l'inchiesta riaperta. Giudici penali e civili divergono sulla causa: la scheda del 1980 riporta entrambe le versioni.
- [x] **De Lorenzo al SIFAR:** 27 dicembre 1955 nella scheda, 28 dicembre nella relazione Alessi, p. 434. **Riportata nella scheda il 27 dicembre 2026.**
- [x] **Addaura:** 21 giugno 1989 nella scheda, «20-21 giugno» nell'audizione antimafia del 26 marzo 2012, pp. 6 e 9. **Riportata nella scheda il 27 dicembre 2026.**
- [x] **Bontate:** 23 aprile 1981 nella scheda, 25 aprile nella Commissione Stragi, tomo VI, p. 188. **Riportata nella scheda il 27 dicembre 2026.**
- [x] **Pecorelli:** 20 marzo 1979 nella scheda, 21 marzo in un elaborato della Commissione Stragi, tomo I. **Riportata nella scheda il 27 dicembre 2026.**
- [x] **G8:** riportati i quasi 600 feriti e oltre 200 arrestati della cronologia della Camera.
- [x] **Pizzolungo (1985):** per la cronologia della Camera Carlo Palermo «resta illeso», per il Ministero dell'Interno è ferito. La scheda segue il Ministero. **Riportata nella scheda il 27 dicembre 2026.**
- [x] **Trattativa (1992):** nel Doc. XXIII n. 16, tomo I, le pp. 378-390 sono l'intervento scritto dell'on. Garavini e le pp. 391-414 quello del sen. Lumia; solo le precedenti (da p. 329) sono le comunicazioni del presidente Pisanu. Non vanno citate come conclusioni della Commissione. Nella scheda Salvo Lima p. 395 è ora attribuita al senatore; tolta p. 335, che riguarda l'attentato all'Addaura.

### Fonti dell'archivio: cosa resta da verificare — Priorità 1: fatti senza un atto ufficiale

- [x] **Operazione Underworld (1942):** fonte della Marina degli Stati Uniti («All Hands»). Il rapporto Herlands non è in rete; il ruolo di Lansky resta sulle monografie.
- [x] **Borghese e Angleton (1945):** intervista ad Angleton del 1976 negli archivi CIA e storia del National Counterintelligence Center. Le date del trasferimento restano discordi e la scheda lo dice.
- [x] **Gladio (1956, 1972 e 1990):** relazione della Commissione stragi, Doc. XXIII n. 51 (1992), e seduta della Camera dell'11 gennaio 1991.
- [x] **Graziani (1950):** Repaci (1952) per sentenza, attenuanti, condono e conferma del 1951. Solo il giorno esatto della liberazione (29 agosto) viene ancora da «Domani».
- [x] **Attentato al Papa (1981):** documento conclusivo dei commissari del centrosinistra della Commissione Mitrokhin e studio dell'IPN polacco.
- [x] **Chinnici (1983):** sentenze in facsimile nel volume della Pontificia Academia Mariana Internationalis.
- [x] **Pizzolungo (1985):** i 30 anni a Galatolo e la conferma del 13 giugno 2023 sono in una dichiarazione del Comune di Erice. Il testo della sentenza non è in rete.
- [x] **Sigonella (1985):** i tre cerchi sono ricostruiti in «The Army Lawyer» (n. 1/2021), letto nella copia archiviata; il rifiuto di consegna anche in un dossier per il Parlamento. La Delta Force è nominata dal «New York Times», citato nello studio.
- [x] **Rostagno (1988):** esito del 27 novembre 2020 dalla Federazione nazionale della stampa, che riprende Adnkronos. Il testo della sentenza non è in rete.
- [x] **Ilaria Alpi (1994):** la decisione del 4 ottobre 2019 è riferita dalla Federazione nazionale della stampa, assistita nel procedimento. Nessun atto parlamentare trovato.
- [x] **Diaz (2001):** sentenza Cestaro e relazione della Cassazione sul 2012. Il totale di 25 condannati e i nomi dei dirigenti restano attribuiti al «Fatto Quotidiano»; il numero dei manifestanti resta discorde.
- [x] **Caso Ruby (2010):** l'assoluzione è richiamata da «Sistema Penale», la sentenza n. 22526/2015 dalla Cassazione n. 26224/2023. Il testo integrale non è stato trovato.

### Fonti dell'archivio: cosa resta da verificare — Priorità 2: stampa o blog da sostituire

- [x] Nascita della Repubblica (Camera dei deputati)
- [x] «Legge Truffa» (relazione del Senato; i 54.988 voti mancanti vengono ancora da «Patria Indipendente», rivista dell'ANPI)
- [x] Crisi della lira (Banca d'Italia e FRUS)
- [x] Elezioni del 1948 (archivio storico delle elezioni del Ministero dell'Interno, aperto con un browser)
- [x] Attentato a Togliatti: bilancio di De Gasperi alla Camera, 30 luglio 1948. La stima del «Sole 24 Ore» resta come versione discorde
- [x] Scomunica dei comunisti (Acta Apostolicae Sedis)
- [x] Moti di Trieste (studio di Pigliucci)
- [x] Schedature FIAT (studio dell'Università di Torino, p. 133, anche per il processo di Napoli)
- [x] Peteano (volume della Pontificia Academia Mariana Internationalis)
- [x] Sequestro Cirillo: la pagina riporta il testo integrale della sentenza della Corte d'assise di Roma del 29 luglio 1985, ora indicata nel nome della fonte
- [x] Contrada e «Trattativa» (HUDOC e Sentenze Web)
- [x] Liste P2: Filodiritto sostituito con un articolo della Protezione civile sulla diretta di Vermicino

### Fonti dell'archivio: cosa resta da verificare — Priorità 3: versioni discordanti da sciogliere

- [x] **Anarchici della Baracca:** la scheda dice notte tra il 26 e il 27 settembre e segnala la data dell'elaborato De Luca.
- [x] **Scomunica:** decisa il 28 giugno, approvata il 30, datata 1° luglio 1949. La data della Camera (12 luglio) è segnalata.
- [x] **Graziani:** le due versioni sono compatibili: in custodia dal 29 aprile 1945, libero circa quattro mesi dopo la condanna.
- [x] **La Torre:** il dispositivo del 1995 (pp. 401-403) condanna Geraci per gli omicidi Reina e Mattarella, non per La Torre. Non controllati i gradi successivi.
- [x] **Rapido 904:** nessun atto scioglie la differenza; la scheda riporta entrambe le cifre.
- [x] **Gladio:** comitato alleato e primo progetto del SIFAR nel 1951, accordo con la CIA nel 1956.
- [x] **Cristina Cirilli:** nessun atto scioglie la differenza; la scheda riporta entrambe le versioni.

### Fonti dell'archivio: cosa resta da verificare — Priorità 4: schede con la sola Treccani come fonte istituzionale

- [x] Esaminate tutte: ognuna ha ora almeno una fonte istituzionale o universitaria, di solito la cronologia della Camera. La fonte aggiunta copre il fatto principale della scheda, non sempre ogni dettaglio.
