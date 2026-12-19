# Regole storiografiche e di integrità del repository (sempre attive)

Valgono per ogni intervento su **DemocrHistory**, anche minimo. Per aggiungere, modificare o verificare eventi usa anche la skill [`democr_history`](../skills/democr_history/SKILL.md).

## 1. Ogni affermazione deve poter essere verificata
- **Non scrivere nulla che non hai letto in una fonte aperta durante il lavoro.** La memoria del modello non è una fonte. Vale per date, numeri, nomi, cariche, esiti processuali, titoli di libri e URL.
- **Indica dove**: ogni documento citato porta la pagina, nel testo e in `fonti`; ogni fonte web porta l'indirizzo della pagina specifica, non della home.
- Se non riesci a verificare, dillo all'utente e lascia fuori l'affermazione. Non colmare il vuoto con una formula plausibile.
- Anche i file di `.agents/` possono sbagliare: se un prontuario contraddice il documento, vale il documento. Segnala la contraddizione e correggi il prontuario.

## 2. Distinguere il livello di accertamento
Non fondere in un'unica narrazione:
1. **Fatti materiali accertati**;
2. **sentenze definitive**, con l'esito esatto;
3. **atti istruttori e parlamentari**, che non sono sentenze: di una relazione specifica se è di maggioranza, di minoranza o un elaborato di singoli commissari;
4. **ricostruzioni storiografiche, inchieste giornalistiche e dichiarazioni di collaboratori**, sempre attribuite.

## 3. Correggere un errore
- Correggilo **nei dati**, in tutti i punti in cui compare, e fermati lì.
- **Non registrare l'errore** in script, regole o prontuari: niente elenchi di «link sbagliati noti», niente note su ciò che non esiste, niente `if` per un singolo evento. Quegli elenchi invecchiano e finiscono per imporre a loro volta un errore.
- Aggiungi un controllo solo se esprime una regola **generale**, che varrebbe anche per un evento mai visto.

## 4. Integrità del repository
- Rileggi da disco i file in `data/` prima di modificarli, per non sovrascrivere le correzioni dell'utente.
- Dopo ogni modifica a `data/` o `Documents/` esegui `validate_archive.py`; se hai toccato dei link, anche `check_links.py`. Un controllo superato riguarda la forma e i link, **non** la verità dei contenuti: non presentarlo come tale.
- Nomi dei file in `Documents/` senza spazi né parentesi, che spezzano i link Markdown. Ogni file va descritto in [`documents_catalog.md`](../skills/democr_history/references/documents_catalog.md).
- L'interfaccia è solo `OpenChronichles.html`, per PC e smartphone: prova ogni modifica in entrambi i formati. `index.html` e `mobile.html` sono semplici rimandi per i vecchi link.
- Commit e push: vedi [`git_workflow.md`](git_workflow.md).
