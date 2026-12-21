#!/usr/bin/env python3
"""Leggibilità delle schede e confronto fra una riscrittura e la versione in Git.

Uso: python3 .agents/skills/democr_history/scripts/check_style.py [--schede N] [--cerca TESTO]
     python3 .agents/skills/democr_history/scripts/check_style.py --confronta HEAD

Senza opzioni elenca le schede dalla meno leggibile. Con --confronta mostra, per ogni scheda
modificata, che cosa è sparito o comparso: numeri, date, nomi, link, pagine, virgolettati, cautele.

Segnala, non giudica: un indice alto non rende vero un testo e un confronto senza differenze non
dimostra che il senso sia rimasto uguale. La rilettura contro le fonti resta necessaria.
"""
import argparse
import collections
import json
import re
import subprocess

from sample_claims import ARCHIVE, ROOT, readable

FIELDS = ("descrizione", "nel_mondo")
LONG_SENTENCE = 30
ABBREVIATIONS = {"art", "artt", "cfr", "col", "dott", "ecc", "gen", "n", "nn", "on", "p", "pp", "sen", "sez", "vol"}
LINK = re.compile(r"\[([^\[\]]+)\]\(((?:[^()]|\([^()]*\))+)\)")
PAGES = re.compile(r",? ?\bpp?\. [\dIVXLC]+(?:-[\dIVXLC]+)?(?:(?:, | e )[\dIVXLC]+(?:-[\dIVXLC]+)?)*")
MONTH = "gennaio|febbraio|marzo|aprile|maggio|giugno|luglio|agosto|settembre|ottobre|novembre|dicembre"
WORD = re.compile(r"[^\W_]+")
# Parole che segnalano attribuzione, dubbio o grado di accertamento.
CAUTION = re.compile(
    r"\b(secondo|ipotes[ie]|presunt\w+|sarebbe\w*|avrebbe\w*|probabil\w+|forse|non|senza|accus\w+|dichiar\w+|"
    r"sostien\w+|ritenut\w+|ritiene|ritengono|definitiv\w+|assol\w+|assoluzion\w+|condann\w+|archivia\w+|"
    r"prescri\w+|annull\w+|insufficienza|presumibil\w+|cosiddett\w+)\b", re.IGNORECASE)


def visible(text):
    """Il testo che legge il pubblico, senza indirizzi né numeri di pagina."""
    text = readable(LINK.sub(lambda m: m[1], text))
    return re.sub(r"\(\s*\)", "", PAGES.sub("", text))


def sentences(text):
    found = []
    for paragraph in filter(str.strip, text.split("\n")):
        start = 0
        for m in re.finditer(r"[.!?][»\")]*\s+(?=[\"«(\[]?[A-ZÀÈÉÌÒÙ0-9])", paragraph):
            before = re.search(r"(\w+)$", paragraph[:m.start()])
            if before and (before[1].lower() in ABBREVIATIONS or re.fullmatch("[A-Z]", before[1])):
                continue
            found.append(paragraph[start:m.end()].strip())
            start = m.end()
        found.append(paragraph[start:].strip())
    return [s for s in found if WORD.search(s)]


def metrics(text):
    text = visible(text)
    words, parts = WORD.findall(text), sentences(text)
    if not words:
        return None
    lengths = [len(WORD.findall(s)) for s in parts]
    return {
        "gulpease": 89 + (300 * len(parts) - 10 * sum(map(len, words))) / len(words),
        "parole": len(words), "media": len(words) / len(parts), "massima": max(lengths),
        "lunghe": sum(n > LONG_SENTENCE for n in lengths), "capoversi": len([p for p in text.split("\n") if p.strip()]),
    }


def show(values):
    return ("Gulpease {gulpease:.0f}, {parole} parole, {media:.0f} per frase (massimo {massima}), "
            "{lunghe} frasi lunghe, {capoversi} capoversi").format(**values)


def events(data):
    return {title: event for section in ("PRE-EVENTI", "EVENTI") for title, event in data.get(section, {}).items()}


def features(event):
    """Gli elementi che una riscrittura non deve perdere, contati per tipo sull'intera scheda."""
    raw = "\n".join(event.get(f) or "" for f in FIELDS)
    text = visible(raw)
    return {
        "numeri": collections.Counter(re.findall(r"\d+(?:[.,:]\d+)*", text)),
        "date": collections.Counter(re.findall(rf"\d+°? (?:{MONTH})|(?:{MONTH}) \d{{4}}", text)),
        "nomi": collections.Counter(re.findall(r"\b[A-ZÀÈÉÌÒÙ][\w'’-]*\w", text)),
        "wikilink": collections.Counter(re.findall(r"\[\[([^\]|]+)", raw)),
        "link e pagine": collections.Counter(
            m[2] + (p[0] if (p := PAGES.match(raw, m.end())) else "") for m in LINK.finditer(raw)),
        "virgolettati": collections.Counter(re.findall(r"«[^»]+»", text)),
        "cautele ed esiti": collections.Counter(w.lower() for w in CAUTION.findall(text)),
    }, text.lower()


def compare(old, new):
    (before, old_text), (after, new_text) = features(old), features(new)
    lines = []
    for kind in before:
        if kind == "cautele ed esiti":  # qui conta anche la quantità: «secondo» può reggere più affermazioni
            lost, added = before[kind] - after[kind], after[kind] - before[kind]
        else:
            lost, added = before[kind].keys() - after[kind].keys(), after[kind].keys() - before[kind].keys()
        if kind == "nomi":  # una parola comune a inizio frase non è un nome
            lost = {w for w in lost if not re.search(rf"\b{re.escape(w.lower())}\b", new_text)}
            added = {w for w in added if not re.search(rf"\b{re.escape(w.lower())}\b", old_text)}
        for label, items in (("spariti", lost), ("comparsi", added)):
            if items:
                values = [f"{w} ×{n}" if n > 1 else w for w, n in sorted(items.items())] \
                    if isinstance(items, collections.Counter) else sorted(items)
                lines.append(f"  {kind}, {label}: " + " | ".join(values))
    for field in sorted(old.keys() | new.keys()):
        if field not in FIELDS and old.get(field) != new.get(field):
            lines.append(f"  campo «{field}» modificato")
    return lines


def main():
    parser = argparse.ArgumentParser(description="Leggibilità delle schede e confronto con Git.")
    parser.add_argument("--confronta", metavar="REVISIONE")
    parser.add_argument("--schede", type=int, default=15, help="quante schede elencare (0 = tutte)")
    parser.add_argument("--cerca", default="", help="solo le schede con questo testo nel titolo")
    args = parser.parse_args()
    current = events(json.loads(ARCHIVE.read_text(encoding="utf-8")))
    chosen = {t: e for t, e in current.items() if args.cerca.lower() in t.lower()}

    if args.confronta:
        path = ARCHIVE.relative_to(ROOT).as_posix()
        old = events(json.loads(subprocess.run(
            ["git", "show", f"{args.confronta}:{path}"], cwd=ROOT, check=True, capture_output=True).stdout))
        changed = [t for t in chosen if t in old and old[t] != chosen[t]]
        for title in changed:
            print(f"\n## {title}")
            for field in FIELDS:
                a, b = metrics(old[title].get(field) or ""), metrics(chosen[title].get(field) or "")
                if a and b:
                    print(f"  {field}\n    prima: {show(a)}\n    dopo:  {show(b)}")
            print("\n".join(compare(old[title], chosen[title])) or "  nessuna differenza negli elementi controllati")
        print(f"\n{len(changed)} schede modificate. Spiega ogni differenza e rileggi comunque contro le fonti.")
        for label, titles in (("nuove", chosen.keys() - old.keys()), ("tolte o rinominate", old.keys() - current.keys())):
            if titles:
                print(f"Schede {label}: " + " | ".join(sorted(titles)))
        return

    rows = sorted(((m["gulpease"], f, t, m) for t, e in chosen.items() for f in FIELDS
                   if (m := metrics(e.get(f) or ""))), key=lambda r: r[:3])
    for _, field, title, values in rows[:args.schede or None]:
        print(f"{title} [{field}]\n  {show(values)}")
    if rows:
        print(f"\n{len(rows)} testi, Gulpease mediano {sorted(r[0] for r in rows)[len(rows) // 2]:.0f}.")


if __name__ == "__main__":
    main()
