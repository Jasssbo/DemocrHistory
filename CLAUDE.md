# Guazzabuglio Politico

Timeline della storia italiana: sito statico senza dipendenze né build, pubblicato con GitHub Pages. I dati devono essere verificabili, attendibili e coerenti. Rispondi in italiano.

- `OpenChronichles.html`: l'unica interfaccia, si adatta a PC e smartphone. `index.html` e `mobile.html` sono solo rimandi per i vecchi link: non aggiungervi nulla.
- `data/DiacroniaDellaRepubblicaItaliana.json`: l'archivio principale (JSON con rientro di 2 spazi, caratteri non codificati).
- `Documents/`: le fonti in PDF, descritte in `.agents/skills/democr_history/references/documents_catalog.md`.
- `.github/workflows/`: validazione a ogni push; link e campione di citazioni ogni settimana.

Per aggiungere, modificare o verificare eventi leggi prima `.agents/skills/democr_history/SKILL.md` e seguine il procedimento.

## Protocollo operativo per modifica e riscrittura delle schede

- **Lotti piccoli (massimo 5-8 schede per turno)**: non riscrivere mai decine di schede in un solo passaggio. Completa verifica, scrittura e controlli di un lotto prima di passare al successivo.
- **Mappa delle fonti prima di toccare il JSON (niente «togliere e rimettere»)**: per ogni scheda apri prima i passi pertinenti dei PDF in `Documents/` e annota `affermazione → fonte + pagina`, distinguendo ciò che è attestato nei PDF da ciò che poggia su fonti secondarie già elencate in `fonti`. Se un dettaglio non compare nei PDF ma non è smentito, **mantienilo** e segnalalo a parte all'utente: non cancellarlo nel dubbio per poi reinserirlo.
- **Prosa coesa e autosufficiente**: ogni scheda deve essere comprensibile da sola a chi non conosce già personaggi, sigle, leggi soprannominate od operazioni; mantieni nello stesso periodo l'intera unità logica (causa ed effetto, scelta e rifiuto, azione e scopo, in media 18-28 parole di prosa) senza mai spezzarla in micro-frasi col punto fermo per gonfiare il Gulpease.
- **Controlli di fine lotto**: esegui `python3 .agents/skills/democr_history/scripts/validate_archive.py --require-nel-mondo` e `python3 .agents/skills/democr_history/scripts/check_style.py --confronta HEAD`, spiegando ogni differenza emersa.

## Regole sempre valide

@.agents/rules/historiographical_and_repo_rules.md
@.agents/rules/git_workflow.md
@.agents/skills/democr_history/references/writing_guide.md
