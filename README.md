# DemocrHistory 🇮🇹📜
### Ricerche storiche in forma di linea del tempo, con fonti verificabili

**DemocrHistory** è un progetto **open source e divulgativo** che ospita ricerche storiche strutturate come linee del tempo: ogni evento ha una scheda con descrizione, contesto internazionale e fonti.

L'archivio principale è **Diacronia della Repubblica Italiana** ([`data/DiacroniaDellaRepubblicaItaliana.json`](data/DiacroniaDellaRepubblicaItaliana.json)): si apre per primo ed è quello su cui sono costruiti i giochi. Il progetto può però ospitare altre ricerche dello stesso tipo, ciascuna in un proprio file JSON nella cartella `data/`.

| Nome | Che cos'è |
|---|---|
| **DemocrHistory** | il progetto e questo repository |
| **Diacronia della Repubblica Italiana** | l'archivio principale: 209 eventi, dal 1805 al 2011 |
| **OpenChronichles** | la pagina web che legge gli archivi e contiene i giochi |

---

## 💡 La Missione

Questo progetto nasce per dare massima visibilità, modernità e fruibilità digitale all'immenso patrimonio informativo raccolto da ricercatori, storici e archivi indipendenti.

> 🔗 **Fonti di riferimento essenziali e archivi storici**:  
> - [Strano Network - Cronologia delle Stragi (1942-2002)](https://www.strano.net/stragi/stragi/crono/indcro.htm) — progetto originale e bibliografia su [strano.net](https://www.strano.net/).  
> - [Portale degli Archivi Nazionali - Ministero della Cultura](https://archivinazionali.cultura.gov.it/) — documentazione archivistica di Stato, fondi storici e atti declassificati.  
> - [Rete degli Archivi per non dimenticare](https://memoria.cultura.gov.it/) — portale istituzionale sulla memoria delle stragi, del terrorismo e della violenza politica (vedi anche la sezione [Documenti Online](https://memoria.cultura.gov.it/documenti-online) con atti processuali, sentenze e relazioni d'inchiesta digitalizzate).

---

## 🌐 Come usare il sito da `github.io`: dalla Ricerca Personale alla Pubblicazione su Git

Chiunque visiti la pagina online tramite **GitHub Pages (`github.io`)** può usarla non solo per consultare l'archivio principale, ma anche come **editor visuale personale** per strutturare una propria ricerca storica in linea temporale, senza dover installare alcun programma e senza che i propri dati vengano inviati a server esterni (tutto avviene localmente nel browser).

### 1️⃣ Creare e salvare una ricerca personale dal browser

1. **Inizia dal Template Guida**: nella colonna di sinistra (su PC) o nella scheda **⚙️ Gestione** (su smartphone), clicca su **📄 Nuovo Archivio**. L'applicazione caricherà un **Template Guida interattivo in 3 punti** che mostra subito un esempio pratico di evento compilato e tutte le istruzioni essenziali.
2. **Imposta il titolo del tuo studio**: clicca su **⚙️ Titolo & Info** per inserire il titolo della tua ricerca (es. *"Cronologia delle Riforme Costituzionali"*) e una breve introduzione che descriva la natura del documento.
3. **Aggiungi e struttura i tuoi eventi**:
   - Clicca su **➕ Nuovo Evento** per inserire ogni tappa della tua ricerca specificando **Anno**, eventuale **Data esatta** (`AAAA-MM-GG`), **Titolo**, **Categorie** (una o più categorie tematiche), **Descrizione**, eventuale contesto internazionale (**Nel Mondo**) e **Fonti** verificabili (sia nazionali sia internazionali).
   - Nella descrizione puoi creare collegamenti automatici alle voci di Wikipedia scrivendo semplicemente `[[Nome Voce]]` (oppure `[[Nome Voce|testo mostrato]]`) e link esterni con `[testo](https://...)`.
   - Se vuoi inserire avvenimenti antecedenti di contesto, scegli *"Pre-Evento (Sezione Preludio)"* nel menu *Tipologia Evento*.
4. **Salva il tuo documento sul dispositivo**:
   - Mentre lavori, ogni modifica viene salvata automaticamente come **bozza nel tuo browser** (`localStorage`), così non perdi il lavoro se chiudi o ricarichi la pagina.
   - Clicca su **⬇️ Scarica JSON** per scaricare subito il file `.json` nella cartella Download predefinita, oppure clicca su **📁 Salva in...** per aprire il selettore di sistema e scegliere manualmente la cartella e il nome del file dove salvarlo.
5. **Riapri la tua ricerca o torna all'archivio principale**:
   - Per riprendere in seguito il tuo lavoro (anche da un altro dispositivo), ti basta aprire la pagina `github.io` e selezionare il tuo file tramite **Carica un JSON Locale**.
   - In qualsiasi momento puoi cliccare sul pulsante **Ricarica Originale** (accanto al nome del file attivo) per tornare a consultare l'archivio principale del sito (`DiacroniaDellaRepubblicaItaliana.json`).

---

### 2️⃣ Come pubblicare la tua ricerca e contribuire tramite Git / GitHub

Se dopo aver strutturato la tua ricerca personale (o dopo aver arricchito l'archivio esistente con nuovi eventi e fonti) desideri **renderla pubblica e metterla a disposizione di tutti**, puoi inviarla al repository tramite **Git / GitHub** in due modi:

#### Metodo A — Direttamente dal browser su GitHub (senza usare il terminale)
Ideale per ricercatori, studenti e contributori che hanno esportato il proprio file `.json` dal sito `github.io`:
1. Esporta il tuo lavoro dal sito cliccando su **⬇️ Scarica JSON** o **📁 Salva in...**.
2. Apri la pagina del repository su GitHub e clicca in alto a destra su **Fork** per creare una copia personale del progetto sul tuo account GitHub.
3. Entra nella cartella [`data/`](data/) del tuo fork:
   - **Per pubblicare una nuova ricerca**: clicca su **Add file &rarr; Upload files** e carica il tuo file `.json` appena esportato.
   - **Per aggiornare l'archivio principale**: apri `data/DiacroniaDellaRepubblicaItaliana.json`, clicca sull'icona della matita (**Edit this file**) e incolla il contenuto del JSON esportato.
   - **Per allegare i documenti PDF citati**: entra nella cartella [`Documents/`](Documents/) e carica i relativi file, solo se [si possono ripubblicare](CONTRIBUTING.md#allegare-un-documento).
4. Clicca su **Commit changes...**, inserisci una breve descrizione del tuo contributo e apri una **Pull Request** verso il repository principale cliccando su **Contribute &rarr; Open pull request**.

#### Metodo B — Tramite Git da riga di comando (terminale)
Per chi preferisce lavorare in locale con `git`:
```bash
# 1. Fai un Fork del repository su GitHub e clona la tua copia in locale
git clone https://github.com/<tuo-username>/DemocrHistory.git
cd DemocrHistory

# 2. Crea un nuovo branch dedicato alla tua ricerca o modifica
git checkout -b ricerca/nome-del-tuo-studio

# 3. Copia il file .json esportato dall'app dentro la cartella data/
#    (ed eventuali documenti PDF/studi dentro Documents/)
cp ~/Scaricati/nome_del_tuo_studio.json data/
cp ~/Scaricati/documento_fonte.pdf Documents/

# 4. Registra e invia le modifiche sul tuo repository GitHub
git add data/ Documents/
git commit -m "Aggiunta ricerca cronologica e documenti: Nome del tuo studio"
git push origin ricerca/nome-del-tuo-studio
```
Dopo il `git push`, apri la pagina del repository su GitHub e clicca sul pulsante **Compare & pull request** per proporre la pubblicazione della tua ricerca a tutti.

---

## 📐 Struttura degli archivi JSON

Un archivio è un solo file di testo in formato JSON: contiene tutta la ricerca e si può leggere e modificare anche senza il sito. La struttura è volutamente essenziale, così da poter essere compilata anche da chi non ha competenze informatiche avanzate.

### 🗂️ Struttura del file

```json
{
  "TITOLO": "Diacronia della Repubblica Italiana",
  "LINGUA": "it",
  "NATURA_DEL_DOCUMENTO": "Breve introduzione alla ricerca.",
  "PRE-EVENTI": {
    "Titolo di un antefatto": { "anno": 1805, "titolo": "Titolo di un antefatto", "...": "..." }
  },
  "EVENTI": {
    "Titolo di un evento": { "anno": 1947, "titolo": "Titolo di un evento", "...": "..." }
  }
}
```

- **`TITOLO`** e **`NATURA_DEL_DOCUMENTO`**: nome e introduzione dell'archivio, mostrati in testa alla pagina.
- **`PRE-EVENTI`** *(opzionale)*: gli antefatti, che nella timeline si attivano dalle opzioni. Nell'archivio principale sono 11.
- **`EVENTI`**: gli eventi della ricerca. Nell'archivio principale sono 198.
- **`CATEGORIE`** *(opzionale)*: categorie personalizzate, con `id`, `label` e `color`. Se manca valgono le otto elencate più avanti; il sito la aggiunge ai file che esporta.

In entrambe le sezioni la chiave di ogni evento coincide con il suo `titolo`. Un modello pronto da compilare è in [`db_template.json`](db_template.json).

### 📝 Struttura di un evento:

```json
{
  "anno": 1947,
  "titolo": "Strage di Portella della Ginestra",
  "data": "1947-05-01",
  "descrizione": "Il 1° maggio 1947 una manifestazione contadina a [[Portella della Ginestra]] è colpita da colpi d'arma da fuoco. Muoiono 11 persone e decine restano ferite.\n\nLa banda di [[Salvatore Giuliano]] viene indicata come responsabile materiale.",
  "nel_mondo": "Nella primavera del 1947 l'Italia rientra negli equilibri nascenti della [[Guerra fredda]]: il 12 marzo la [[Dottrina Truman]] formalizza il contenimento antisovietico nel Mediterraneo e in maggio i partiti comunisti escono dai governi di coalizione sia in Francia sia in Italia.",
  "fonti": [
    {
      "Strano Network": "https://www.strano.net/stragi/stragi/crono/crono47.htm"
    }
  ],
  "fonti_nel_mondo": [
    {
      "Wikipedia - Dottrina Truman": "https://it.wikipedia.org/wiki/Dottrina_Truman"
    }
  ]
}
```

### 🔑 Campi dell'evento:

- **`anno`** *(obbligatorio)*: Anno numerico dell'evento (es. `1947`).
- **`titolo`** *(obbligatorio)*: Nome sintetico dell'evento.
- **`data`** *(opzionale)*: Data in formato stringa: completa (`"1947-05-01"`), oppure solo anno e mese (`"1956-11"`) o solo anno (`"1970"`) quando il giorno non è accertato. Se omessa, l'interfaccia mostra l'anno.
- **`descrizione`** *(obbligatorio)*: Racconto dell'evento in prosa chiara. Il primo capoverso riassume il fatto in 2-3 frasi; i capoversi si separano con una riga vuota (`\n\n`). I link sono integrati nel testo: per integrare il link in una parola basterà usare le doppie quadre `[[nome_pagina]]`  oppure `[[nome_pagina|testo_alternativo]]`, in questo modo il link verrà creato automaticamente.
- **`nel_mondo`** *(opzionale)*: Contestualizzazione internazionale sintetica dell'evento (scenario geopolitico contemporaneo, influenze e ripercussioni internazionali; supporta `[[Wikilink]]`, link Markdown e paragrafi separati da `\n`).
- **`fonti`** *(opzionale)*: Lista di oggetti con il nome della fonte e il relativo URL `[ { "Nome Fonte": "https://url.com" } ]`.
- **`fonti_nel_mondo`** *(opzionale)*: Lista di oggetti con le fonti specifiche del contesto internazionale `[ { "Nome Fonte": "https://url.com" } ]`.
- **`categorie`** *(opzionale)*: Lista di una o più categorie dell'evento, es. `"categorie": ["mafia", "politico"]`. Valori ammessi:

  | Valore | Categoria | Colore |
  |---|---|---|
  | `politico` | Politico | 🟢 verde |
  | `servizi_segreti` | Servizi segreti | 🔵 blu |
  | `mafia` | Mafia | ⚫ nero |
  | `gruppi_terroristici` | Gruppi terroristici | 🔴 rosso |
  | `massoneria` | Massoneria | 🟣 viola |
  | `clero` | Clero | ⚪ bianco |
  | `re` | Re | 🟡 giallo |
  | `cronaca` | Cronaca | 🟠 arancione |

  Nell'archivio principale la validazione automatica richiede anche `categorie`, `fonti` e `nel_mondo`.

  Nell'interfaccia le categorie si scelgono dal form di inserimento/modifica e si possono usare per filtrare la timeline.

---

## 🔗 Come inserire i link nella descrizione

Per rendere la creazione dei contenuti semplice ed intuitiva, l'interfaccia supporta diverse modalità di inserimento dei link:

### 1. Wikilink (Scrittura rapida - Consigliato)
Basta racchiudere il nome della voce di Wikipedia tra doppie parentesi quadre:
- `[[Portella della Ginestra]]` &rarr; crea in automatico il link alla pagina Wikipedia `https://it.wikipedia.org/wiki/Portella_della_Ginestra`.
- `[[Salvatore Giuliano|Giuliano]]` &rarr; se vuoi mostrare un testo diverso dal nome della pagina Wikipedia.

### 2. Auto-linking tramite campo `"wikipedia"`
Puoi scrivere il testo in italiano normale senza simboli e aggiungere nell'evento una lista di termini da collegare a Wikipedia:
```json
{
  "anno": 1947,
  "titolo": "Strage di Portella della Ginestra",
  "descrizione": "Una manifestazione contadina a Portella della Ginestra fu colpita...",
  "wikipedia": ["Portella della Ginestra", "Salvatore Giuliano"]
}
```

### 3. Markdown classico
Puoi anche usare il formato Markdown standard: `[testo visibile](https://url.com)`.

### 4. Link a Documenti e Studi Locali (Cartella `Documents/`)
Puoi inserire i tuoi documenti storici, saggi, atti giudiziari o relazioni in formato PDF direttamente nella cartella `Documents/` e richiamarli o linkarli all'interno degli eventi:
- **Nella descrizione**: usa il formato Markdown con il percorso relativo, es. `[Relazione Anselmi (1984)](Documents/CommissioneP2-RelazioneAnselmi-1984.pdf), p. 12`.
- **Nelle fonti dell'evento**: inserisci il percorso relativo come valore dell'oggetto fonte, con la pagina in coda al nome:
  ```json
  "fonti": [
    { "Commissione P2 - Relazione conclusiva Anselmi (1984), p. 12": "Documents/CommissioneP2-RelazioneAnselmi-1984.pdf" }
  ]
  ```
L'interfaccia web riconosce automaticamente i documenti salvati in `Documents/` rendendoli cliccabili e consultabili direttamente dal browser.

---

## 📁 Altri formati JSON accettati

Oltre alla struttura descritta sopra, l'interfaccia legge anche file con gli eventi in una lista (`"eventi": [...]`) e file con gli eventi direttamente al primo livello, come questo:

```json
{
  "struttura_file": {
    "titolo": "Cronologia Storica",
    "natura_del_documento": "Raccolta di eventi essenziali."
  },
  "Strage di Portella della Ginestra": {
    "anno": 1947,
    "titolo": "Strage di Portella della Ginestra",
    "data": "1947-05-01",
    "descrizione": "...",
    "fonti": [...]
  },
  "Assassinio di Matteotti": {
    "anno": 1924,
    "titolo": "Assassinio di Matteotti",
    "descrizione": "...",
    "fonti": [...]
  }
}
```

---

## 🎲 Dagli archivi ai giochi

I tre giochi leggono gli eventi dell'**archivio attivo**: quello principale, un altro scelto dal menu, un file caricato dal dispositivo o la bozza in corso. Usano sia `EVENTI` sia `PRE-EVENTI`, e quando si cambia archivio la partita ricomincia. Nessun gioco modifica l'archivio.

| Gioco | Che cosa legge dall'archivio | Che cosa è scritto in `OpenChronichles.html` | Con un altro archivio |
|---|---|---|---|
| **Prima o dopo** (quando) | `anno`, `data`, `titolo`, `categorie` | nulla | funziona con almeno 3 eventi |
| **L'impiccato** (chi) | `titolo`, `descrizione`, `data`, `categorie` e i link `[[...]]` alle persone | `HANG_PEOPLE`: 100 persone con le varianti del loro nome | funziona solo se almeno una di queste persone compare in due o più eventi |
| **Passo falso** (come) | `data`, `titolo`, `categorie` | `STEP_QUESTIONS`: 80 domande con risposte, spiegazione e fonte | funziona solo per gli eventi con la stessa `data` e lo stesso `titolo` |

### Come L'impiccato sceglie le persone
Il gioco conta in quanti eventi compare ciascuna persona dell'elenco, con un link o con il nome intero, e tiene le 50 più citate. Il campo `nel_mondo` non conta. L'elenco si genera con `update_hangman_people.py`, che riconosce le persone attraverso Wikipedia e Wikidata: una persona nuova entra in gioco solo dopo averlo rilanciato.

### Come è fatta una domanda di Passo falso
Le domande sono in JSON, ma dentro la pagina e non in `data/`: ogni file di quella cartella è trattato come un archivio, e le risposte false devono restare separate dai fatti verificati.

```json
{
  "data": "1992-05-23",
  "titolo": "Strage di Capaci: uccisione di Giovanni Falcone, Francesca Morvillo e agenti di scorta",
  "tipo": "attentato",
  "domanda": "Come viene ucciso il giudice Giovanni Falcone?",
  "giusta": "Una carica, nascosta in un cunicolo sotto la strada, scoppia al passaggio delle auto",
  "false": [
    "Un camion carico di tritolo, fermo sulla corsia di emergenza, scoppia accanto alle auto",
    "Un razzo, lanciato da un'altura vicina, colpisce la prima auto della scorta"
  ],
  "spiegazione": "...",
  "fonte": "Corte d'assise di Firenze, sentenza del 6 giugno 1998, p. 896; ...",
  "evita": []
}
```

- **`data` e `titolo`** collegano la domanda alla scheda e devono essere identici a quelli dell'archivio: se la scheda cambia titolo o data, la domanda non compare più finché non si aggiorna anche lei.
- **`tipo`** raggruppa le domande simili. Delle tre risposte sbagliate, a turno una o due sono risposte giuste di altre domande dello stesso tipo; le altre vengono da `false`.
- **`evita`** elenca gli eventi da cui non prendere risposte, perché sarebbero vere o ambigue anche qui.
- **`spiegazione` e `fonte`** compaiono dopo la risposta.

### Che cosa succede quando si aggiunge un evento
- **Prima o dopo** lo usa subito.
- **L'impiccato** lo conta subito per le persone già in elenco.
- **Passo falso** lo propone solo dopo che qualcuno ha scritto e verificato una domanda.

---

## 🖥️ Come funziona l'interfaccia (`OpenChronichles.html`)

L'applicazione web è **zero-dependency**: HTML5, CSS3 e JavaScript puro in un solo file autonomo, senza framework né fasi di build. La stessa pagina riconosce il dispositivo e si adatta:

- **Su PC**: layout a tre colonne, con gestione file e opzioni a sinistra, ricerca, filtri e timeline al centro (navigabile anche da tastiera con `Tab` + `Invio`/`Spazio`) e scheda di dettaglio a destra. In cima alla scheda lo switch **In Italia / Nel Mondo** alterna la narrazione nazionale con il contesto internazionale. Il pulsante **Gioca con gli eventi** nell'intestazione apre i tre giochi a tutto schermo.
- **Su smartphone**: barra di navigazione inferiore a 5 schede (*Timeline*, *Dettagli*, *Nel Mondo*, *Giochi*, *Gestione*), filtri categoria scorrevoli, pulsante flottante (`+`) per l'inserimento rapido e modali a comparsa dal basso.

L'estetica è minimale e monocromatica, così che **gli unici colori siano quelli delle categorie degli eventi**. Il tema (`Chiaro` color crema / `Scuro` antracite) viene ricordato dal browser. Per forzare un formato si può aggiungere all'indirizzo `?view=desktop` o `?view=mobile`.

`index.html` e `mobile.html`, le due interfacce precedenti, ora rimandano a questa pagina: i vecchi link continuano a funzionare.

Il rapporto tra i giochi e i file JSON è spiegato in [Dagli archivi ai giochi](#-dagli-archivi-ai-giochi).

**🎲 Gioco «Prima o dopo»**: compare un evento dell'archivio attivo senza la sua data e va collocato nel punto giusto della linea del tempo, che cresce a ogni risposta esatta. A parità di anno l'ordine non conta. Al primo errore la partita finisce e mostra il punteggio; nulla viene salvato.

**🪑 Gioco «L'impiccato»**: si indovina, una lettera alla volta, una delle 50 persone più citate nell'archivio attivo. Il primo indizio è un evento con data, categorie e titolo; dopo il primo errore se ne legge la descrizione e dopo il terzo compare un secondo evento. Al quarto errore la partita finisce; nulla viene salvato.

**🪜 Gioco «Passo falso»**: compare un evento e si sceglie fra quattro risposte come è successo. Per ogni evento il primo errore fa inciampare l'omino, il secondo lo fa cadere dalle scale e chiude la partita. Le risposte sbagliate sono in parte scritte apposta e in parte prese da altri eventi; dopo la risposta compaiono spiegazione e fonte. Ogni partita comincia dagli eventi non ancora usciti: per questo il browser ricorda quali domande sono già comparse, e nient'altro. Le domande oggi sono 80.

### 1. Caricamento Dati e Bozze Automatiche (`localStorage`)
- **Avvio intelligente**: all'apertura, l'app verifica prima la presenza di una bozza di lavoro salvata nel browser (`localStorage` con chiave `democrhistory_auto_draft_v2`). Se non è presente alcuna bozza, carica automaticamente l'archivio predefinito `data/DiacroniaDellaRepubblicaItaliana.json` senza occupare spazio in `localStorage` finché l'utente non effettua modifiche.
- **Controllo aggiornamenti (`FNV-1a` hash)**: quando viene creata una bozza locale a partire dal file principale, l'app calcola un'impronta veloce (`hashText`) del JSON originale. Alle aperture successive confronta l'impronta della bozza con quella del file sul server (includendo `nel_mondo` e `fonti_nel_mondo` nel confronto canonico `buildArchiveFingerprint`) e mostra un avviso se l'archivio originale è stato aggiornato nel frattempo.

### 2. Parser JSON Flessibile e Conservazione dei Dati (`parseArchiveData`)
- **Riconoscimento multi-formato**: il parser accetta indifferentemente archivi strutturati con `PRE-EVENTI` (attivabili dal pannello *Opzioni Timeline*) ed `EVENTI` annidati o a livello radice, sia sotto forma di dizionario `{ "Titolo": { ... } }` sia come lista `[ ... ]`.
- **Normalizzazione categorie**: la funzione `normalizeCategories()` converte automaticamente in ID standard anche eventuali sinonimi scritti a mano nel JSON (es. `politica` &rarr; `politico`, `terrorismo` &rarr; `gruppi_terroristici`, `chiesa`/`vaticano` &rarr; `clero`).
- **Preservazione campi extra (`_rawExtra`)**: se un evento nel JSON contiene proprietà aggiuntive non previste dal form visuale, queste vengono conservate in `_rawExtra` (insieme a `wikipedia` e `link`) e ri-esportate intatte al momento del salvataggio.

### 3. Ricerca, Filtri, Auto-Linking, Sicurezza e Memory Safety
- **Indicizzazione e Caching Memory-Safe con `WeakMap`**:
  - `searchTextCache`: indicizza una sola volta per evento i soli campi testuali ricercabili (`anno`, `data`, `titolo`, `descrizione`, `nel_mondo`, `categorie`, nomi delle `fonti` e delle `fonti_nel_mondo`). La barra di ricerca applica un debounce di `150ms` per mantenere fluida la digitazione.
  - `eventRegexCache` e `renderedEventHtmlCache`: pre-compilano le espressioni regolari dei termini `wikipedia`/`link` e memorizzano nella cache l'HTML già trasformato di titolo e descrizione per ciascun oggetto evento. Poiché le `WeakMap` mantengono riferimenti deboli alle chiavi oggetto, quando un evento viene modificato, eliminato o sostituito dal caricamento di un nuovo archivio, il Garbage Collector del browser libera automaticamente la memoria senza alcun memory leak.
  - **Gestione pulita di File, Blob e DOM**: i listener sono delegati sui contenitori statici (`#timeline`, `#detail`, `#fonti-container`, `#file-status`) evitando di allocare gestori per singola card; i buffer di `FileReader` vengono rilasciati subito dopo il parsing JSON e gli Object URL generati per l'esportazione (`URL.createObjectURL`) vengono revocati automaticamente dopo l'avvio del download.
- **Filtro Categorie e Indicatori Visivi**: i pulsanti categoria filtrano la timeline con logica `OR` (inclusa la voce *Senza categoria*) mostrando il conteggio aggiornato degli eventi corrispondenti alla ricerca attiva. Le card con più categorie generano dinamicamente una barra laterale multicolore (`linear-gradient` CSS).
- **Sicurezza e Sanitizzazione XSS**:
  - Tutti i testi vengono sottoposti a escaping HTML (`escapeHtml`) prima dell'inserimento nel DOM.
  - La funzione `sanitizeUrl()` valida gli URL nei link Markdown `[testo](url)`, nel dizionario `link` e nelle `fonti`, ammettendo esclusivamente protocolli sicuri (`http://`, `https://` o percorsi relativi `/` e `./`) con attributi `target="_blank" rel="noopener noreferrer"`.
  - Tutte le azioni interattive sulle card e sui dettagli usano *event delegation* con ID validati (`/^evt_[a-zA-Z0-9_-]{1,64}$/`), evitando qualsiasi `onclick` inline generato dinamicamente.

### 4. Editor Visuale ed Esportazione (`downloadJSON` e `saveAsJSON`)
- **Gestione completa dal browser**: tramite i modali dedicati è possibile aggiungere o modificare eventi (principali o pre-eventi), associare più categorie e fonti dinamiche, modificare titolo e descrizione dell'archivio, oppure creare un **📄 Nuovo Archivio** che carica automaticamente il template guida di base.
- **Doppio sistema di salvataggio su disco**:
  - **⬇️ Scarica JSON (`downloadJSON`)**: serializza l'archivio ordinato cronologicamente (gestendo eventuali titoli duplicati con suffissi progressivi sulla chiave JSON) e avvia immediatamente il download standard tramite `Blob` nella cartella Download del dispositivo.
  - **📁 Salva in... (`saveAsJSON`)**: utilizza la **File System Access API** (`window.showSaveFilePicker`) per aprire la finestra di dialogo del sistema operativo e permettere all'utente di scegliere esattamente in quale cartella e con quale nome salvare il file `.json` (con fallback automatico per la scelta del nome file sui browser privi di `showSaveFilePicker`).

---

## 📂 Struttura del Repository

```text
DemocrHistory/
├── OpenChronichles.html # Il sito: un'unica interfaccia per PC e smartphone
├── index.html          # Rimando a OpenChronichles.html (vecchi link)
├── mobile.html         # Rimando a OpenChronichles.html (vecchi link)
├── db_template.json    # Modello JSON essenziale per nuovi archivi
├── data/               # Archivi JSON: il principale è DiacroniaDellaRepubblicaItaliana.json, altre ricerche si aggiungono qui
├── Documents/          # Documenti storici, relazioni d'inchiesta, atti declassificati e studi (PDF, saggi)
├── funfacts/           # Curiosità, non ancora usate nel sito
├── .agents/            # Regole, procedura e script di controllo per la cura dell'archivio
├── .github/workflows/  # Controlli automatici su GitHub
├── Implementazioni Future.md # Lavori aperti in alto, storico di quelli conclusi in fondo
├── CLAUDE.md           # Istruzioni per gli assistenti IA
├── CONTRIBUTING.md     # Come contribuire
├── LICENZE.md          # Quale licenza vale per ciascuna parte
├── LICENSE             # Testo della GNU GPL v3 (codice)
├── LICENSE-CC-BY-SA-4.0.txt # Testo della CC BY-SA 4.0 (testi e dati)
└── README.md           # Documentazione del progetto
```

---

## ✅ Controlli sull'archivio

| Controllo | Quando | Che cosa verifica |
|---|---|---|
| `validate_archive.py` | a ogni push e pull request | struttura, date, categorie, documenti esistenti, presenti tra le fonti e citati con la pagina |
| `check_passo_falso.py` | a ogni push e pull request | domande del gioco «Passo falso»: evento esistente, campi completi, risposte tutte diverse |
| `check_links.py` | ogni lunedì | link a Wikipedia e agli altri siti ancora raggiungibili |
| `sample_claims.py` | ogni lunedì | estrae 5 citazioni da confrontare **a mano** con il documento |

Gli script sono in `.agents/skills/democr_history/scripts/`, richiedono solo Python 3 e si possono eseguire anche in locale:

```bash
python3 .agents/skills/democr_history/scripts/validate_archive.py --require-nel-mondo
python3 .agents/skills/democr_history/scripts/check_passo_falso.py
python3 .agents/skills/democr_history/scripts/check_links.py
python3 .agents/skills/democr_history/scripts/sample_claims.py
```

I primi tre controllano la forma e i link, **non** la verità dei fatti. Per questo serve il quarto: gli elenchi da verificare si trovano su GitHub in *Actions &rarr; Controllo settimanale*.

---

## 👐 Riepilogo Rapido per Contribuire

1. **Crea o aggiorna una ricerca dal sito (`github.io` o in locale)**: usa **📄 Nuovo Archivio** per partire dal template guida (oppure modifica l'archivio attivo) ed esporta il file con **⬇️ Scarica JSON** o **📁 Salva in...**.
2. **Condividi via Git / GitHub**: carica il tuo file `.json` nella cartella `data/` e apri una **Pull Request** seguendo i passaggi illustrati nella sezione [Come pubblicare la tua ricerca e contribuire tramite Git / GitHub](#-2%EF%B8%8F%E2%83%A3-come-pubblicare-la-tua-ricerca-e-contribuire-tramite-git--github).
3. **Leggi [CONTRIBUTING.md](CONTRIBUTING.md)**: spiega come segnalare un errore, quali documenti si possono allegare e con quale licenza si pubblicano i contributi.

---

## 📜 Licenza e Crediti

Il progetto è libero: chiunque può usarlo, modificarlo e ridistribuirlo, citando la provenienza e lasciando aperte allo stesso modo le versioni modificate che pubblica.

- **Codice**: [GNU GPL, versione 3 o successiva](LICENSE).
- **Testi e dati** (archivi, domande dei giochi, guide): [Creative Commons Attribuzione - Condividi allo stesso modo 4.0](LICENSE-CC-BY-SA-4.0.txt).
- **Documenti in `Documents/`**: non sono opera del progetto, che non concede diritti su di essi. Ciascuno segue le regole di chi lo ha prodotto.
- **Ricerche create con l'editor**: restano di chi le scrive.

In [LICENZE.md](LICENZE.md) trovi i dettagli e la riga da usare per citare il progetto.

- **Ringraziamenti speciali**: A tutti i ricercatori e in particolare a **Strano Network** per la loro preziosa opera di documentazione e storiografia digitale.
