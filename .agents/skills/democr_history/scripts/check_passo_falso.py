#!/usr/bin/env python3
"""Controlla la forma delle domande del gioco «Passo falso» in OpenChronichles.html.

Uso: python3 .agents/skills/democr_history/scripts/check_passo_falso.py

Verifica che ogni domanda sia completa e corrisponda a una sola scheda dell'archivio principale.
NON verifica che la risposta giusta sia vera né che le altre siano false: per quello si aprono le fonti.
"""

import json
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
PAGE = os.path.join(REPO, "OpenChronichles.html")
ARCHIVE = os.path.join(REPO, "data", "DiacroniaDellaRepubblicaItaliana.json")
BLOCK = re.compile(r"// INIZIO DOMANDE PASSO FALSO\n(.*?)// FINE DOMANDE PASSO FALSO", re.DOTALL)
TEXT_FIELDS = ("data", "titolo", "tipo", "domanda", "giusta", "spiegazione", "fonte")
# Wikipedia si cita sempre con la fonte che mostra in nota, o dicendo che la nota manca
WIKIPEDIA_NOTE = re.compile(r"\bcita\b|non indica una fonte")
# Una domanda può prendere in prestito due risposte: servono almeno altre due domande del suo tipo
MIN_LENDERS = 2


def is_text(value):
    return isinstance(value, str) and bool(value.strip())


def check(questions, cards):
    errors = []
    titles = {title for _, title in cards}
    for i, q in enumerate(questions, 1):
        where = f"domanda {i} ({q.get('titolo', 'senza titolo')})"
        missing = [f for f in TEXT_FIELDS if not is_text(q.get(f))]
        if missing:
            errors.append(f"{where}: campi mancanti o vuoti: {', '.join(missing)}")
            continue
        false, avoid = q.get("false"), q.get("evita")
        if not isinstance(false, list) or len(false) != 2 or not all(map(is_text, false)):
            errors.append(f"{where}: «false» deve contenere due risposte")
            continue
        if not isinstance(avoid, list):
            errors.append(f"{where}: «evita» deve essere una lista, anche vuota")
            continue
        found = cards[(q["data"], q["titolo"])]
        if found != 1:
            errors.append(f"{where}: {found} schede con data {q['data']} e questo titolo, attesa una")
        errors += [f"{where}: titolo inesistente in «evita»: {t}" for t in avoid if t not in titles]
        if "wikipedia" in q["fonte"].lower() and not WIKIPEDIA_NOTE.search(q["fonte"]):
            errors.append(f"{where}: Wikipedia citata senza la fonte che mostra in nota")
        lenders = [o for o in questions if o is not q and o.get("tipo") == q["tipo"] and o.get("titolo") not in avoid]
        if len(lenders) < MIN_LENDERS:
            errors.append(f"{where}: solo {len(lenders)} domande di tipo «{q['tipo']}» da cui prendere risposte")
        answers = [q["giusta"], *false, *(o.get("giusta", "") for o in lenders)]
        errors += [f"{where}: risposta ripetuta: {a}" for a, n in Counter(answers).items() if n > 1]
    keys = Counter((q.get("data"), q.get("titolo")) for q in questions)
    errors += [f"scheda usata da {n} domande: {key[1]}" for key, n in keys.items() if n > 1]
    return errors


def main():
    with open(PAGE, encoding="utf-8") as f:
        block = BLOCK.search(f.read())
    if not block:
        sys.exit("Blocco delle domande non trovato in OpenChronichles.html")
    try:
        questions = json.loads(block.group(1))
    except json.JSONDecodeError as e:
        sys.exit(f"Il blocco delle domande non è JSON valido: {e}")
    with open(ARCHIVE, encoding="utf-8") as f:
        archive = json.load(f)
    cards = Counter(
        (card.get("data", ""), card["titolo"])
        for section in ("PRE-EVENTI", "EVENTI") for card in archive[section].values()
    )
    errors = check(questions, cards)
    for error in errors:
        print(f"ERRORE {error}")
    if errors:
        sys.exit(1)
    print(f"Passo falso: {len(questions)} domande a posto (forma, non contenuto).")


if __name__ == "__main__":
    main()
