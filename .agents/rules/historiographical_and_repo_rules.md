# Regole storiografiche e di integrità del repository (sempre attive)

Valgono per ogni intervento su **DemocrHistory**, anche minimo. Per aggiungere, modificare o verificare eventi usa anche la skill [`democr_history`](../skills/democr_history/SKILL.md).

## 1. Ogni affermazione deve poter essere verificata
- **Non scrivere nulla che non hai letto in una fonte aperta durante il lavoro.** La memoria del modello non è una fonte. Vale per date, numeri, nomi, cariche, esiti processuali, titoli di libri e URL.
- **Indica dove**: ogni documento citato porta la pagina, nel testo e in `fonti`; ogni fonte web porta l'indirizzo della pagina specifica, non della home.
- **Wikipedia si cita con la sua fonte**: accanto alla voce indica la fonte che Wikipedia mostra in nota per quella frase («voce «X», che cita…»), aprendo la voce per leggerla. Se la frase non ha una nota, scrivilo («non indica una fonte»): non prestarle la nota di una frase vicina. La fonte in nota è riferita, non letta: se è raggiungibile, aprila e cita direttamente quella.
- Se non riesci a verificare, dillo all'utente e lascia fuori l'affermazione. Non colmare il vuoto con una formula plausibile.
- Anche i file di `.agents/` possono sbagliare: se un prontuario contraddice il documento, vale il documento. Segnala la contraddizione e correggi il prontuario.

## 2. Distinguere il livello di accertamento
Non fondere in un'unica narrazione:
1. **Fatti materiali accertati**;
2. **sentenze definitive**, con l'esito esatto;
3. **atti istruttori e parlamentari**, che non sono sentenze: di una relazione specifica se è di maggioranza, di minoranza o un elaborato di singoli commissari;
4. **ricostruzioni storiografiche, inchieste giornalistiche e dichiarazioni di collaboratori**, sempre attribuite.

### Quando due fonti ufficiali non concordano
- Se due atti ufficiali, entrambi pertinenti e coerenti con il contesto, danno informazioni diverse su un punto **fondamentale** (data, luogo, numero di vittime, autori, dinamica, esito di un processo, causa o responsabilità), la scheda **riporta entrambe le versioni**, ciascuna con il suo atto e la sua pagina. Non sceglierne una e tacere l'altra, neppure se una sembra più probabile.
- Di ciascuna fonte di' che cos'è (sentenza e grado, relazione di maggioranza o di minoranza, dichiarazione di un ministro, cronologia redazionale) e di che data è: il lettore deve poter pesare le due versioni da solo.
- Non è una discordanza una decisione superata da un grado di giudizio successivo: si raccontano entrambe in ordine e si dice quale è definitiva. Lo stesso vale per un errore materiale che l'atto stesso corregge.
- **Anche una differenza piccola va detta nella scheda** (un giorno, un orario, una cifra, una divisa, il nome di un luogo) quando aiuta il lettore a farsi un'idea propria dell'evento: basta una frase breve, con ciascuna versione attribuita alla sua fonte. Se una data o una cifra è stata corretta nel tempo, racconta i passaggi in ordine e di' perché è cambiata. Restano fuori solo i refusi evidenti, che si segnalano all'utente.
- La data della scheda segue la ricostruzione ufficiale più recente e motivata; le altre date restano nel testo.

## 3. Correggere un errore
- Correggilo **nei dati**, in tutti i punti in cui compare, e fermati lì.
- **Non registrare l'errore** in script, regole o prontuari: niente elenchi di «link sbagliati noti», niente note su ciò che non esiste, niente `if` per un singolo evento. Quegli elenchi invecchiano e finiscono per imporre a loro volta un errore.
- Aggiungi un controllo solo se esprime una regola **generale**, che varrebbe anche per un evento mai visto.

## 4. Integrità del repository
- Rileggi da disco i file in `data/` prima di modificarli, per non sovrascrivere le correzioni dell'utente.
- Dopo ogni modifica a `data/` o `Documents/` esegui `validate_archive.py`; se hai toccato dei link, anche `check_links.py`. Un controllo superato riguarda la forma e i link, **non** la verità dei contenuti: non presentarlo come tale.
- Nomi dei file in `Documents/` senza spazi né parentesi, che spezzano i link Markdown. Ogni file va descritto in [`documents_catalog.md`](../skills/democr_history/references/documents_catalog.md).
- L'interfaccia è solo `OpenChronichles.html`, per PC e smartphone: prova ogni modifica in entrambi i formati. `index.html` e `mobile.html` sono semplici rimandi per i vecchi link.
- **Promemoria sempre aggiornato**: alla fine di ogni lotto aggiorna `Implementazioni Future.md` prima della consegna. Vi vanno gli atti non trovati (con i luoghi già cercati), i file troppo grandi o non scaricabili (con il link), le affermazioni che poggiano solo su compilazioni o stampa, le discordanze tra fonti e ogni informazione utile a un lavoro futuro. Ciò che è scritto solo nella risposta all'utente va perduto. Spunta le voci risolte e spostale nello «Storico» in fondo al file: in alto restano solo i lavori aperti.
- Commit e push: vedi [`git_workflow.md`](git_workflow.md).
