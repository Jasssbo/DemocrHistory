#!/usr/bin/env python3
"""Controlli offline sulla forma degli archivi in data/.

Uso: python3 .agents/skills/democr_history/scripts/validate_archive.py [--require-nel-mondo] [file.json ...]

Verifica struttura, coerenza interna e presenza dei PDF. NON verifica che i fatti siano
veri né che una fonte dica ciò che le viene attribuito: quello richiede di aprire la fonte.
I link online si controllano con check_links.py.

Qui stanno solo regole generali. Un errore puntuale si corregge nei dati e basta: non va
aggiunto come caso particolare in questo file.
"""

import datetime
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
CATALOG = os.path.join(HERE, "..", "references", "documents_catalog.md")
SCHEMA = os.path.join(HERE, "..", "resources", "event_schema.json")

DEFAULT_CATEGORIES = {
    "politico", "servizi_segreti", "mafia", "gruppi_terroristici", "massoneria", "clero", "re",
    "cronaca",
}
TYPES = {"string": str, "integer": int, "array": list, "object": dict}
MD_LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
# Punto preciso di un documento: «, p. 12», «, pp. 12-14, 20 e 31», «, p. IX»; «frontespizio» e
# «lettera di trasmissione» quando si rinvia al documento nel suo insieme.
_PAGE = r"[\dIVXLC]+(?:-[\dIVXLC]+)?"
LOCATOR = re.compile(rf", (?:pp?\. {_PAGE}(?:(?:, | e ){_PAGE})*|frontespizio|lettera di trasmissione(?: e pp?\. {_PAGE}(?:(?:, | e ){_PAGE})*)?)(?!\w)")
GENERIC_SOURCE = re.compile(r"wikipedia|strano\s+network|strano\.net|\btreccani\b", re.IGNORECASE)


def check_schema(value, rule, where):
    """Applica le sole parole chiave JSON Schema usate in event_schema.json."""
    expected = TYPES[rule["type"]] if "type" in rule else None
    if expected and (not isinstance(value, expected) or isinstance(value, bool)):
        return [f"{where}: atteso {rule['type']}, trovato {value!r}"]
    errors = []
    if isinstance(value, str):
        if len(value.strip()) < rule.get("minLength", 0):
            errors.append(f"{where}: testo vuoto o troppo corto ({len(value.strip())} caratteri)")
        if len(value) > rule.get("maxLength", len(value)):
            errors.append(f"{where}: {len(value)} caratteri, massimo {rule['maxLength']}")
        if "pattern" in rule and not re.search(rule["pattern"], value):
            errors.append(f"{where}: formato non valido {value!r}")
    elif isinstance(value, int):
        if not rule.get("minimum", value) <= value <= rule.get("maximum", value):
            errors.append(f"{where}: valore fuori intervallo {value}")
    elif isinstance(value, list):
        if len(value) < rule.get("minItems", 0):
            errors.append(f"{where}: lista vuota")
        if rule.get("uniqueItems") and any(v in value[:i] for i, v in enumerate(value)):
            errors.append(f"{where}: elementi duplicati")
        for i, item in enumerate(value):
            errors += check_schema(item, rule.get("items", {}), f"{where}[{i}]")
    elif isinstance(value, dict):
        if len(value) < rule.get("minProperties", 0):
            errors.append(f"{where}: oggetto vuoto")
        errors += [f"{where}: campo '{k}' mancante" for k in rule.get("required", []) if k not in value]
        props, extra = rule.get("properties", {}), rule.get("additionalProperties")
        for k, v in value.items():
            sub = props.get(k, extra if isinstance(extra, dict) else None)
            if sub:
                errors += check_schema(v, sub, f"{where}.{k}")
    return errors


def is_paged(url):
    """Documento impaginato: un file di Documents/ o un PDF online."""
    return url.startswith("Documents/") or re.sub(r"[?#].*", "", url).lower().endswith(".pdf")


def check_documents():
    """Documents/ e catalogo devono elencare gli stessi file, con nomi utilizzabili nei link."""
    on_disk = set(os.listdir(os.path.join(REPO, "Documents")))
    with open(CATALOG, encoding="utf-8") as f:
        cataloged = set(re.findall(r"^\| `Documents/([^`]+)`", f.read(), re.MULTILINE))
    errors = [f"Documents/{n}: spazi o parentesi nel nome" for n in sorted(on_disk) if re.search(r"[\s()]", n)]
    errors += [f"Documents/{n}: assente da documents_catalog.md" for n in sorted(on_disk - cataloged)]
    errors += [f"documents_catalog.md: file inesistente Documents/{n}" for n in sorted(cataloged - on_disk)]
    return errors, on_disk


def check_event(key, ev, where, schema, categories, on_disk, require_world):
    errors = check_schema(ev, schema, where)
    if errors:
        return errors  # i controlli seguenti presuppongono tipi corretti

    if ev["titolo"] != key:
        errors.append(f"{where}: la chiave JSON differisce da 'titolo' ({ev['titolo']!r})")
    errors += [f"{where}: categoria sconosciuta {c!r}" for c in ev["categorie"] if c not in categories]

    date = ev.get("data", "")
    if date:
        try:
            datetime.date.fromisoformat((date + "-01-01")[:10])
        except ValueError:
            errors.append(f"{where}: data inesistente {date!r}")
        if int(date[:4]) != ev["anno"]:
            errors.append(f"{where}: 'data' {date} e 'anno' {ev['anno']} non coincidono")

    if require_world and not ev.get("nel_mondo"):
        errors.append(f"{where}: 'nel_mondo' mancante")

    cited, listed = set(), set()
    for field in ("descrizione", "nel_mondo"):
        text = ev.get(field, "")
        if re.sub(r"\[\[[^\[\]]+\]\]", "", text).count("[[") or re.sub(r"\[\[[^\[\]]+\]\]", "", text).count("]]"):
            errors.append(f"{where}.{field}: wikilink [[...]] malformato")
        links = MD_LINK.findall(text)
        errors += [f"{where}.{field}: documento citato senza pagina {m[1]}" for m in MD_LINK.finditer(text)
                   if is_paged(m[1]) and not LOCATOR.match(text, m.end())]
        cited |= {u for u in links if u.startswith("Documents/")}
        # Conta solo il testo visibile: un URL o il titolo di un wikilink non sono prosa.
        prose = re.sub(r"\[\[[^\]|]+\|([^\]]+)\]\]", r"\1", text)
        prose = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", prose)
        if GENERIC_SOURCE.search(prose):
            errors.append(f"{where}.{field}: compilazione generica citata nella prosa (va solo nelle fonti)")
    for field in ("fonti", "fonti_nel_mondo"):
        urls = [u for source in ev.get(field, []) for u in source.values()]
        errors += [f"{where}.{field}: pagina mancante nel nome della fonte {name!r}"
                   for source in ev.get(field, []) for name, u in source.items()
                   if is_paged(u) and not any(m.end() == len(name) for m in LOCATOR.finditer(name))]
        listed |= set(urls)
        errors += [f"{where}.{field}: stessa fonte elencata più volte {u}" for u in sorted(set(urls)) if urls.count(u) > 1]
        errors += [f"{where}.{field}: né URL http(s) né Documents/: {u!r}" for u in urls
                   if not u.startswith(("http://", "https://", "Documents/"))]
    errors += [f"{where}: documento citato nel testo ma assente dalle fonti: {u}" for u in sorted(cited - listed)]
    errors += [f"{where}: documento inesistente {u}" for u in sorted(cited | listed)
               if u.startswith("Documents/") and u[len("Documents/"):].split("#")[0] not in on_disk]
    return errors


def check_archive(path, schema, on_disk, require_world):
    errors = []

    def no_duplicates(pairs):
        # json.load terrebbe in silenzio solo l'ultima di due chiavi uguali, perdendo un evento.
        keys = [k for k, _ in pairs]
        errors.extend(f"{os.path.basename(path)}: chiave JSON duplicata {k!r}" for k in sorted(set(keys)) if keys.count(k) > 1)
        return dict(pairs)

    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f, object_pairs_hook=no_duplicates)
    except (OSError, ValueError) as e:
        return [f"{path}: {e}"], 0
    sections = {s: data[s] for s in ("PRE-EVENTI", "EVENTI") if isinstance(data, dict) and isinstance(data.get(s), dict)}
    if not sections:
        return errors + [f"{path}: nessuna sezione PRE-EVENTI o EVENTI"], 0
    categories = {c["id"] for c in data.get("CATEGORIE", []) if isinstance(c, dict) and c.get("id")} or DEFAULT_CATEGORIES
    count = 0
    for section, events in sections.items():
        for key, ev in events.items():
            count += 1
            errors += check_event(key, ev, f"{section} > {key[:60]}", schema, categories, on_disk, require_world)
    return errors, count


def main():
    args = sys.argv[1:]
    require_world = "--require-nel-mondo" in args
    paths = [a for a in args if a != "--require-nel-mondo"] or sorted(glob.glob(os.path.join(REPO, "data", "*.json")))
    with open(SCHEMA, encoding="utf-8") as f:
        schema = json.load(f)
    errors, on_disk = check_documents()
    total = 0
    for path in paths:
        found, count = check_archive(path, schema, on_disk, require_world)
        errors += found
        total += count
    for e in errors:
        print(f"ERRORE  {e}")
    print(f"{total} eventi, {len(on_disk)} documenti, {len(errors)} errori di forma.")
    print("Non verificati qui: verità dei fatti, aderenza alle fonti, link online (check_links.py).")
    return 1 if errors or not total else 0


if __name__ == "__main__":
    sys.exit(main())
