---
name: democr_history
description: Curatela storiografica, verifica delle fonti e formattazione del database cronologico di DemocrHistory. Usa questa skill ogni volta che devi aggiungere, modificare, arricchire o verificare eventi storici, confrontare sentenze o relazioni parlamentari, catalogare documenti in Documents/ e strutturare schede JSON per il progetto.
---

# DemocrHistory: curatela del database

L'archivio principale è `data/DiacroniaDellaRepubblicaItaliana.json`. Valgono sempre le [regole del repository](../../rules/historiographical_and_repo_rules.md); qui c'è il procedimento per applicarle.

| Riferimento | Quando serve |
|---|---|
| [`writing_guide.md`](references/writing_guide.md) | Scrivere o riscrivere il testo di una scheda |
| [`documents_catalog.md`](references/documents_catalog.md) | Sapere che cosa è, e che cosa non è, ciascun PDF in `Documents/` |
| [`legal_historiography_guide.md`](references/legal_historiography_guide.md) | Riferire atti giudiziari e parlamentari |
| [`authoritative_archives.md`](references/authoritative_archives.md) | Cercare fonti esterne |
| [`categories.md`](references/categories.md) | Assegnare le categorie |
| [`event_schema.json`](resources/event_schema.json) | Tipi e limiti dei campi (lo legge il validatore) |

## 1. Procedimento

Nelle revisioni su più schede procedi per lotti di **5-8 schede per turno**, completando lettura delle fonti, riscrittura e controlli del lotto prima di passare al successivo.

1. **Leggi** da disco la scheda attuale e cerca nell'archivio altre schede sugli stessi fatti.
2. **Apri le fonti.** Parti dai PDF pertinenti e leggi il passo che ti serve, non solo il titolo. Alcuni PDF sono scansioni senza testo: vanno guardati come immagini. Se non puoi leggere una fonte, non usarla.
3. **Associa ogni affermazione a un passo.** Prima di scrivere prepara l'elenco: affermazione, fonte, pagina, livello di accertamento. Ciò che resta senza passo non entra nella scheda.
4. **Cerca il disaccordo.** Confronta almeno due fonti indipendenti. Wikipedia e una pagina che la riprende sono una sola fonte. Se le fonti divergono, riporta la divergenza: quando sono entrambe ufficiali e il punto è fondamentale, la scheda dà le due versioni con atto e pagina (regola in `.agents/rules/historiographical_and_repo_rules.md`, sezione 2). Per i processi controlla se esistono decisioni successive al documento.
5. **Scrivi** la scheda secondo la sezione 3 e la [guida di scrittura](references/writing_guide.md). Per riscrivere una scheda esistente segui la sezione 6 della guida.
6. **Rileggi contro le fonti**, non contro la tua bozza: date, numeri, nomi, esiti. Controlla che le altre schede sugli stessi fatti non dicano il contrario.
7. **Esegui i controlli:**
   ```bash
   python3 .agents/skills/democr_history/scripts/validate_archive.py --require-nel-mondo
   python3 .agents/skills/democr_history/scripts/check_links.py
   ```
   `--require-nel-mondo` vale per l'archivio principale.
   In `check_links.py` «NON VERIFICATO» non vuol dire rotto: alcuni siti respingono i controlli automatici o rispondono molto lentamente. Il link resta nella scheda; chiedi all'utente di aprirlo con un browser e annota l'esito in `Implementazioni Future.md`, «File ufficiali rimasti sul web».
   `check_style.py` segnala le anomalie di leggibilità e frammentazione (`--frammentate` ordina per eccesso di micro-frasi); con `--confronta HEAD` mostra che cosa è sparito o comparso in una riscrittura.
   `sample_claims.py` estrae alcune citazioni a caso da confrontare con il documento: usalo per le revisioni, non come prova che il resto sia corretto.
   `update_hangman_people.py --scrivi` aggiorna le persone del gioco «L'impiccato» in `OpenChronichles.html` (serve la rete: interroga Wikipedia e Wikidata); senza `--scrivi` stampa solo la classifica.
   `check_passo_falso.py` controlla la forma delle domande del gioco «Passo falso», scritte in `OpenChronichles.html`: lancialo se cambi titolo o data di una scheda. Una domanda nuova segue le regole delle schede: il «come» si scrive solo dopo aver aperto la fonte e porta la pagina in `fonte`; la risposta giusta non contiene nomi, luoghi o date; le due false sono false secondo le fonti, anche in parte, non attribuiscono reati a persone reali e almeno una è lunga quanto la giusta, che altrimenti si riconosce; in `evita` vanno gli eventi dello stesso tipo la cui risposta giusta sarebbe vera o ambigua anche qui.
8. **Aggiorna `Implementazioni Future.md`** con atti non trovati, file troppo grandi o non scaricabili, affermazioni senza riscontro ufficiale, discordanze e altre informazioni utili in futuro.
9. **Consegna** all'utente il riepilogo delle modifiche, l'elenco del punto 3 e tutto ciò che non hai potuto verificare. Non fare commit.

## 2. Fonti

In ordine di peso:
1. **Documenti primari**: sentenze, ordinanze, relazioni parlamentari, carte declassificate. **Cerca prima nel catalogo**: se l'atto è già in `Documents/`, non cercarlo di nuovo online; `grep 'Documents/NomeFile' data/*.json` mostra le pagine già citate e che cosa provano.
   - Se usi un atto ufficiale in PDF che manca (Parlamento, magistratura, ministeri, autorità, corti internazionali), salvalo in `Documents/`, descrivilo nel catalogo dopo averne letto il frontespizio, con il link all'originale, e cita la copia locale.
   - Restano sul web, con il loro link: opere di autori o editori privati (tesi, saggi, articoli, anche se ospitate da un ente pubblico), atti che il sito d'origine non permette di scaricare, file oltre 95 MB (GitHub li rifiuta a 100) e sentenze che chiedono di omettere le generalità delle persone. Il link porta al file stesso o, se non è possibile, alla pagina del sito ufficiale da cui si apre; va messo sia nel testo sia in `fonti`, con la pagina citata.
2. **Studi e archivi istituzionali**: monografie di autore ed editore verificabili, Treccani, CSM, archivi di Stato e parlamentari.
3. **Compilazioni**: Wikipedia, Strano Network. Servono a orientarsi; per esiti giudiziari e fatti controversi non bastano da sole. Di Wikipedia si riporta sempre anche la fonte che la voce mostra in nota per quella frase, oppure che la nota manca.
4. **Stampa dell'epoca**: documenta la cronaca e la ricezione, non l'accertamento.

**Prima gli organi ufficiali.** Per ogni fatto cerca l'atto o il sito dell'organo competente: Parlamento, magistratura, ministeri, forze dell'ordine, archivi di Stato, corti internazionali, università. Se copre lo stesso fatto, citalo al posto dell'articolo di giornale. La stampa privata resta solo per ciò che nessuna fonte ufficiale documenta, attribuita nel testo e segnalata all'utente. Anche un atto ufficiale va qualificato: un'interrogazione o un elaborato di singoli commissari riporta la tesi di chi lo firma.

Esclusi: siti senza fonti, blog personali, copie non ufficiali di atti.

**Nel testo** cita per nome le fonti specifiche (un atto, una monografia, uno studio) e indica sempre il punto in cui si trova l'informazione:
- **PDF** (in `Documents/` o online): pagina subito dopo il link, nel testo, e in coda al nome della fonte, in `fonti`: `[Relazione Anselmi (1984)](Documents/CommissioneP2-RelazioneAnselmi-1984.pdf), p. 12`; più pagine: `, pp. 12-14, 20 e 31`. Vale la pagina stampata; se manca, quella del PDF (vedi il catalogo). Solo quando rinvii al documento intero, per esempio alla sua approvazione, usa `, frontespizio` o `, lettera di trasmissione`. Il validatore segnala le citazioni senza pagina.
- **Pagine web**: l'indirizzo della pagina specifica, mai la home del sito.
- **Libri**: la pagina, se l'hai letta. Se hai potuto vedere solo la scheda dell'editore, dillo all'utente e non attribuire al libro passi precisi.

 Wikipedia, Strano Network e Treccani non si nominano nella prosa: vanno solo in `fonti`.

Uno stesso documento si cita sempre con lo stesso nome, quello del catalogo, e conta come una sola fonte. Ogni documento citato nel testo compare anche in `fonti` o `fonti_nel_mondo`.

## 3. Scheda

```json
"Titolo dell'evento": {
  "anno": 1947,
  "titolo": "Titolo dell'evento",
  "data": "1947-05-01",
  "categorie": ["mafia", "politico"],
  "descrizione": "Testo con [[Voce di Wikipedia|testo mostrato]] e [Nome dell'atto](Documents/File.pdf), p. 12.",
  "nel_mondo": "Contesto internazionale.",
  "fonti": [{ "Nome della fonte, p. 12": "Documents/File.pdf" }],
  "fonti_nel_mondo": [{ "Nome della fonte": "https://..." }]
}
```

- **Un evento per scheda.** Due fatti stanno insieme solo se una fonte documenta il legame: stesso disegno, stessi autori, stesso processo, o l'uno conseguenza diretta dell'altro. Vicinanza di date, stesso tema o stessa area politica non bastano: servono due schede, ognuna con la sua data e le sue fonti. Un antefatto o un esito giudiziario non è un secondo evento. Segnali da controllare: un titolo che unisce fatti con «e», date lontane, un «intanto» o «parallelamente» nel testo.
- **Chiave e `titolo`** coincidono. Il titolo è compiuto e dice chi, che cosa, dove (massimo 120 caratteri).
- **`data`**: ISO. Se il giorno o il mese non sono accertati usa `AAAA-MM`, `AAAA` o la stringa vuota; non inventare un giorno.
- **`descrizione`**: di norma 160-280 parole, in capoversi, con una sintesi iniziale di 2-3 periodi; fino a 450 quando servono a non omettere dati importanti (più gradi di giudizio, ricostruzioni contrastanti, molte vittime). Niente riempitivi, ma non tagliare mai le qualificazioni e gli antefatti necessari a capire il fatto senza conoscenze pregresse.
- **`nel_mondo`**: di norma 80-150 parole, obbligatorio nell'archivio principale. Riporta legami documentati con l'evento; se esiste solo una coincidenza temporale, presentala come tale senza suggerire un nesso causale.
- **Wikilink**: usa il titolo della voce che tratta proprio quel soggetto. Controlla omonimi e reindirizzamenti con `check_links.py --redirect`.

## 4. Lingua

- Chiara per chi ha la licenza media o il diploma: struttura, lunghezza delle frasi e termini tecnici sono nella [guida di scrittura](references/writing_guide.md).
- Prosa enciclopedica completa, secondo il [Manuale di stile di Wikipedia](https://it.wikipedia.org/wiki/Aiuto:Manuale_di_stile): niente stile telegrafico, soggetti espliciti.
- Tono neutrale: nessun aggettivo emotivo, niente «grazie a» per fatti criminali, niente nessi causali che la fonte non afferma.
- Virgolette basse «...», date estese (`1° maggio 1947`), minuscola per le cariche (*presidente del Consiglio*).
