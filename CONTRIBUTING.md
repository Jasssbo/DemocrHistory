# Come contribuire

Non serve saper programmare: anche segnalare una data sbagliata è un contributo utile.

## Segnalare un errore

[Apri una segnalazione](../../issues) e indica:

1. il titolo della scheda;
2. la frase da correggere;
3. la fonte che la smentisce, con la pagina o il link preciso.

## Proporre una scheda o una ricerca

Il [README](README.md) spiega come scrivere con l'editor del sito e inviare il file, anche senza usare il terminale. Prima di inviare, controlla che:

- ogni affermazione venga da una fonte che hai aperto e letto;
- ogni documento sia citato con la pagina e ogni sito con l'indirizzo della pagina precisa;
- accuse, sentenze non definitive e sentenze definitive siano distinte;
- le ipotesi siano attribuite a chi le sostiene;
- le parole siano tue: riassumi le fonti e usa le virgolette per le citazioni brevi.

Le regole complete sono nelle [regole storiografiche](.agents/rules/historiographical_and_repo_rules.md) e nella [guida di scrittura](.agents/skills/democr_history/references/writing_guide.md).

## Allegare un documento

Carica un PDF in `Documents/` solo se è un atto ufficiale, se è nel pubblico dominio o se chi ne ha i diritti ne permette la pubblicazione. Libri, articoli e saggi protetti si citano con titolo, autore, pagina e link, senza allegare il file.

Ogni documento aggiunto va descritto nel [catalogo](.agents/skills/democr_history/references/documents_catalog.md).

## Modificare il codice

Il sito è un unico file, `OpenChronichles.html`, senza librerie né programmi da installare. Prova ogni modifica sia nel formato PC sia in quello smartphone.

Se tocchi l'archivio o le domande dei giochi, esegui questi controlli:

```bash
python3 .agents/skills/democr_history/scripts/validate_archive.py --require-nel-mondo
python3 .agents/skills/democr_history/scripts/check_passo_falso.py
```

## Licenza dei contributi

Quando invii un contributo:

- resti autore di ciò che hai scritto, anche se usi uno pseudonimo;
- lo pubblichi con le licenze del progetto: **GPL-3.0-or-later** per il codice, **CC BY-SA 4.0** per testi e dati;
- confermi di poterlo fare, perché è opera tua o perché la sua licenza è compatibile.

I dettagli sono in [LICENZE.md](LICENZE.md).
