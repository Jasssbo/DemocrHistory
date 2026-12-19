#!/usr/bin/env python3
"""Estrae a caso citazioni di documenti da confrontare a mano con il PDF.

Uso: python3 .agents/skills/democr_history/scripts/sample_claims.py [quante] [seme]
Di norma 5, diverse ogni volta; con lo stesso seme il campione si ripete.
"""
import json
import pathlib
import random
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
ARCHIVE = ROOT / "data" / "DiacroniaDellaRepubblicaItaliana.json"
_PAGE = r"[\dIVXLC]+(?:-[\dIVXLC]+)?"
CITATION = re.compile(
    r"\[([^\[\]]+)\]\((Documents/[^)]+)\)"
    rf"(, (?:pp?\. {_PAGE}(?:(?:, | e ){_PAGE})*|frontespizio|lettera di trasmissione)(?!\w))?"
)
# Fine frase: punto seguito da spazio e maiuscola, escluse abbreviazioni come «p. 12» o «art. 4».
SENTENCE_END = re.compile(r"(?:(?<=[^\W\d_]{4}[.!?])|(?<=[\d»)\]][.!?]))\s+(?=[A-ZÈÀ«\[])")


def citations(data):
    for section in ("PRE-EVENTI", "EVENTI"):
        for title, event in data.get(section, {}).items():
            for field in ("descrizione", "nel_mondo"):
                for sentence in SENTENCE_END.split(event.get(field) or ""):
                    for match in CITATION.finditer(sentence):
                        yield title, field, sentence, match


def readable(text):
    text = CITATION.sub(lambda m: m[1] + (m[3] or ""), text)
    return re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", text).strip()


def main():
    amount = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    rng = random.Random(sys.argv[2] if len(sys.argv) > 2 else None)
    found = list(citations(json.loads(ARCHIVE.read_text(encoding="utf-8"))))
    without_page = sum(1 for *_, match in found if not match[3])
    print("## Citazioni da verificare a mano\n")
    print("Apri il documento e controlla che dica proprio questo. Se non lo dice, correggi la scheda.\n")
    for title, field, sentence, match in rng.sample(found, min(amount, len(found))):
        page = (match[3] or "").strip(" ,") or "pagina non indicata: trovala e aggiungila"
        print(f"- [ ] **{title}** (`{field}`)\n  - Affermazione: {readable(sentence)}")
        print(f"  - Fonte: {match[1]}, `{match[2]}`\n  - Pagina: {page}")
    print(f"\nCitazioni di documenti nell'archivio: {len(found)}, di cui {without_page} senza pagina.")


if __name__ == "__main__":
    main()
