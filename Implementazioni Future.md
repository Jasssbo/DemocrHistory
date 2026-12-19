# Future Implementazioni

### Mappa interattiva con tutti i posti di cui si sa il luogo preciso e la data (anche approssimativa) per vedere nel tempo in quali zone geografiche si sono concentrati più casi e di che tipo

### Curiosità del giorno dalla cartella /funfacts da affiancare a «Oggi nella storia»

### Fonti dell'archivio: cosa resta da verificare (aggiornato al 19 dicembre 2026)

**Obiettivo:** ogni fatto poggia su un atto o un archivio ufficiale. La stampa privata resta solo dove non c'è altro, attribuita nel testo. Procedimento e regole sono in `.agents/skills/democr_history/SKILL.md`, sezione «Fonti».

#### A che punto siamo

- 179 eventi, 29 documenti in `Documents/`. Ultimi controlli: 0 errori di forma, 0 link rotti. Alcuni indirizzi non sono verificabili in automatico: Quirinale, Marina degli Stati Uniti e le sentenze su `italgiure.giustizia.it`, aperte e lette a mano (il sito non invia la catena completa dei certificati).
- Priorità 1, 2, 3 e 4 esaminate tutte. Le voci senza spunta sono quelle in cui manca ancora un atto ufficiale: accanto è scritto dove si è già cercato. Le schede corrispondenti si chiudono con un capoverso «Documentazione mancante»: quando si trova l'atto, aggiornare la scheda e togliere il capoverso.
- 8 schede citano ancora giornali, agenzie o siti giuridici privati, quasi sempre accanto a fonti ufficiali: Togliatti, Graziani, Baracca, Rostagno (solo per il 2014), Diaz, Cogne, Avetrana e Banca Rasini (testo della Cassazione del 2014).
- L'ultima revisione (priorità 4, attentato al treno Torino-Roma, Banca Rasini) va riletta con `git diff -- data` prima del commit.
- I workflow di `.github/workflows/` non sono mai stati visti girare su GitHub: controllare la scheda Actions dopo il primo push.

#### Priorità 1: fatti senza un atto ufficiale

- [x] **Operazione Underworld (1942):** fonte della Marina degli Stati Uniti («All Hands»). Il rapporto Herlands non è in rete; il ruolo di Lansky resta sulle monografie.
- [x] **Borghese e Angleton (1945):** intervista ad Angleton del 1976 negli archivi CIA e storia del National Counterintelligence Center. Le date del trasferimento restano discordi e la scheda lo dice.
- [ ] **Anarchici della Baracca (1970):** nessun atto oltre all'elaborato De Luca. Cercato in rete tra gli atti delle Commissioni stragi e Antimafia: servono le carte della Procura o dell'Archivio di Stato di Frosinone.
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

#### Priorità 2: stampa o blog da sostituire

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
- [ ] Casi di cronaca: chiusi Erba (Cassazione n. 18064/2025), Garlasco e Yara. Per Cogne la condanna irrevocabile è in una sentenza del Tribunale di Torino, ma i sedici anni solo su un sito giuridico privato. Per Avetrana la Cassazione n. 10425/2022 ricorda la condanna di Sabrina Misseri, ma gli ergastoli e Cosima Serrano solo su un sito giuridico privato
- [x] Liste P2: Filodiritto sostituito con un articolo della Protezione civile sulla diretta di Vermicino

#### Priorità 3: versioni discordanti da sciogliere

- [x] **Anarchici della Baracca:** la scheda dice notte tra il 26 e il 27 settembre e segnala la data dell'elaborato De Luca.
- [x] **Scomunica:** decisa il 28 giugno, approvata il 30, datata 1° luglio 1949. La data della Camera (12 luglio) è segnalata.
- [x] **Graziani:** le due versioni sono compatibili: in custodia dal 29 aprile 1945, libero circa quattro mesi dopo la condanna.
- [x] **La Torre:** il dispositivo del 1995 (pp. 401-403) condanna Geraci per gli omicidi Reina e Mattarella, non per La Torre. Non controllati i gradi successivi.
- [x] **Rapido 904:** nessun atto scioglie la differenza; la scheda riporta entrambe le cifre.
- [x] **Gladio:** comitato alleato e primo progetto del SIFAR nel 1951, accordo con la CIA nel 1956.
- [x] **Cristina Cirilli:** nessun atto scioglie la differenza; la scheda riporta entrambe le versioni.

#### Priorità 4: schede con la sola Treccani come fonte istituzionale

- [x] Esaminate tutte: ognuna ha ora almeno una fonte istituzionale o universitaria, di solito la cronologia della Camera. La fonte aggiunta copre il fatto principale della scheda, non sempre ogni dettaglio.
- [ ] **Oro di Dongo (1945):** cattura e fucilazione sono nella cronologia della Camera. L'oro, gli omicidi e il processo di Padova del 1957 poggiano solo su Wikipedia: servono gli atti della Corte d'assise di Padova o gli Archivi di Stato di Como e Padova.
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
5. Spuntare la voce qui. Se la ricerca non dà risultati, annotare dove si è cercato.

Richiesta da dare all'assistente: «Riprendi la verifica delle fonti da `Implementazioni Future.md`, partendo dalle voci senza spunta».
