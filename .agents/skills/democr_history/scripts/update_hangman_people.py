#!/usr/bin/env python3
"""Persone più citate nell'archivio, per il gioco «L'impiccato» di OpenChronichles.html.

Uso:
  python3 .agents/skills/democr_history/scripts/update_hangman_people.py            # mostra la classifica
  python3 .agents/skills/democr_history/scripts/update_hangman_people.py --scrivi   # aggiorna l'elenco nel gioco

Opzioni: --file data/Archivio.json (predefinito: l'archivio principale), --mostra N (righe stampate, 60).

Come lavora:
1. raccoglie i bersagli dei link [[...]] di titoli e descrizioni (nel_mondo escluso);
2. chiede a Wikipedia a quale voce porta ogni bersaglio, seguendo i reindirizzamenti: così
   «Salvatore Riina» e «Totò Riina» diventano la stessa persona;
3. chiede a Wikidata quali voci sono persone (istanza di Q5, «essere umano») e il loro cognome (P734);
4. conta, come fa il gioco, le schede con un link alla persona o con il suo nome intero nel testo,
   poi le menzioni totali, e ordina.

Con --scrivi sostituisce in OpenChronichles.html il blocco tra i marcatori
«INIZIO ELENCO GENERATO» e «FINE ELENCO GENERATO» con tutte le persone citate in almeno due schede
(fino a 100): il gioco ricalcola poi i primi 50 sull'archivio caricato.
Nient'altro del file viene toccato. Uscita: 0 riuscito, 2 rete o API non raggiungibili.
"""

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
ARCHIVE = os.path.join(REPO, "data", "DiacroniaDellaRepubblicaItaliana.json")
PAGE = os.path.join(REPO, "OpenChronichles.html")
# Wikimedia rifiuta (429) i client senza un nome descrittivo
AGENT = {"User-Agent": "DemocrHistory-people-count/1.0 (script locale; python-urllib)"}
BATCH = 50  # massimo di titoli o voci per richiesta ammesso dalle API
MIN_EVENTS = 2  # il gioco mostra due eventi diversi
MAX_WRITTEN = 100
BEGIN = "// INIZIO ELENCO GENERATO"
END = "// FINE ELENCO GENERATO"

LINK_RE = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\(((?:[^()]|\([^()]*\))+)\)")
DISAMBIG_RE = re.compile(r"\s*\([^)]*\)\s*$")
ROMAN_RE = re.compile(r"^[IVXLC]+$")
# Particelle che fanno parte del cognome quando lo precedono: De Gasperi, dalla Chiesa, La Torre
PARTICLES = {"de", "del", "della", "delle", "dei", "degli", "di", "da", "dal", "dalla", "dalle", "la", "lo", "li", "van", "von"}


def api(url, params):
    query = urllib.parse.urlencode({**params, "format": "json"})
    for attempt in range(4):
        try:
            req = urllib.request.Request(f"{url}?{query}", headers=AGENT)
            with urllib.request.urlopen(req, timeout=30) as res:
                data = json.load(res)
            time.sleep(0.3)
            return data
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as err:
            if attempt == 3:
                raise RuntimeError(f"{url}: {err}") from err
            wait = 2 * (attempt + 1)
            if isinstance(err, urllib.error.HTTPError) and err.headers.get("Retry-After", "").isdigit():
                wait = max(wait, int(err.headers["Retry-After"]))
            time.sleep(wait)


def plain(raw):
    """Testo come lo legge il gioco: link ridotti al testo visibile."""
    text = MD_LINK_RE.sub(r"\1", raw or "")
    return LINK_RE.sub(lambda m: m.group(2) or m.group(1), text)


def forms_regex(forms):
    """Forme intere, dalla più lunga, con confini di parola e maiuscole rispettate (come nel gioco)."""
    # Una forma che comincia con una particella minuscola («dalla Chiesa») vale anche a inizio frase
    items = sorted({v for f in forms if f for v in (f, f[:1].upper() + f[1:])}, key=len, reverse=True)
    if not items:
        return None
    alts = "|".join(re.sub(r"['’]", lambda m: "['’]", re.escape(f)) for f in items)
    return re.compile(rf"(?<![^\W_])(?:{alts})(?![^\W_])")


def count(regex, text):
    return len(regex.findall(text)) if regex else 0


def load_events(path):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    events = []
    for key in ("EVENTI", "PRE-EVENTI"):
        block = data.get(key) or {}
        values = block.values() if isinstance(block, dict) else block
        events.extend(v for v in values if isinstance(v, dict) and v.get("titolo"))
    scanned = []
    for ev in events:
        raw = f"{ev.get('titolo') or ''}\n{ev.get('descrizione') or ''}"
        links = [(m.group(1).strip(), (m.group(2) or "").strip()) for m in LINK_RE.finditer(raw)]
        scanned.append({"ev": ev, "links": links, "plain": plain(raw)})
    return scanned


def resolve_titles(targets):
    """Bersaglio del link → (titolo della voce, elemento Wikidata), seguendo i reindirizzamenti."""
    resolved = {}
    targets = sorted(targets)
    for i in range(0, len(targets), BATCH):
        chunk = targets[i:i + BATCH]
        data = api("https://it.wikipedia.org/w/api.php", {
            "action": "query", "redirects": 1, "prop": "pageprops", "ppprop": "wikibase_item",
            "titles": "|".join(chunk),
        })
        query = data.get("query", {})
        step = {}
        for item in query.get("normalized", []) + query.get("redirects", []):
            step[item["from"]] = item["to"]
        pages = {p["title"]: p for p in query.get("pages", {}).values()}
        for title in chunk:
            final, seen = title, set()
            while final in step and final not in seen:
                seen.add(final)
                final = step[final]
            page = pages.get(final)
            qid = page and page.get("pageprops", {}).get("wikibase_item")
            if qid:
                resolved[title] = (final, qid)
    return resolved


def fetch_entities(ids, props):
    out = {}
    ids = sorted(set(ids))
    for i in range(0, len(ids), BATCH):
        data = api("https://www.wikidata.org/w/api.php", {
            "action": "wbgetentities", "ids": "|".join(ids[i:i + BATCH]), "props": props, "languages": "it",
        })
        out.update(data.get("entities", {}))
    return out


def claim_ids(entity, prop):
    ids = []
    for claim in entity.get("claims", {}).get(prop, []):
        value = claim.get("mainsnak", {}).get("datavalue", {}).get("value")
        if isinstance(value, dict) and value.get("id"):
            ids.append(value["id"])
    return ids


def is_full_name(text):
    """Forma utile come nome intero: almeno due parole, tutte maiuscole tranne le particelle."""
    words = text.split()
    return len(words) >= 2 and all(w[:1].isupper() or w.lower() in PARTICLES for w in words)


def guess_surname(name, family_names):
    """Cognome da Wikidata se compare nel nome, altrimenti ultime parole con le particelle."""
    for fam in sorted(family_names, key=len, reverse=True):
        match = re.search(rf"(?<!\w){re.escape(fam)}(?!\w)", name, re.IGNORECASE)
        if match and fam.lower() != name.lower():
            return name[match.start():match.end()]
    words = name.replace(",", " ").split()
    if len(words) < 2 or ROMAN_RE.match(words[-1]):
        return ""
    start = len(words) - 1
    while start > 1 and words[start - 1].lower() in PARTICLES:
        start -= 1
    return " ".join(words[start:])


def build_people(scanned):
    targets = {t for s in scanned for t, _ in s["links"]}
    resolved = resolve_titles(targets)
    entities = fetch_entities([qid for _, qid in resolved.values()], "claims|labels|aliases")
    humans = {qid for qid, ent in entities.items() if "Q5" in claim_ids(ent, "P31")}
    family_ids = {fid for qid in humans for fid in claim_ids(entities[qid], "P734")}
    family = fetch_entities(family_ids, "labels") if family_ids else {}

    people = {}
    for target, (title, qid) in resolved.items():
        if qid not in humans:
            continue
        person = people.setdefault(qid, {"qid": qid, "titolo": DISAMBIG_RE.sub("", title).strip(),
                                         "link": set(), "altri": set(), "forme": {}})
        person["link"].add(target)

    # Nome da indovinare: la forma che l'archivio usa più spesso nei link alla persona
    # (testo visibile o bersaglio), così il gioco chiede il nome come lo legge chi usa il sito
    by_target = {t: people[resolved[t][1]] for t in resolved if resolved[t][1] in people}
    for s in scanned:
        for target, label in s["links"]:
            person = by_target.get(target)
            if not person:
                continue
            form = label or DISAMBIG_RE.sub("", target).strip()
            if is_full_name(form):
                person["forme"][form] = person["forme"].get(form, 0) + 1
    for person in people.values():
        forms = person.pop("forme")
        person["nome"] = max(forms, key=lambda f: (forms[f], f == person["titolo"])) if forms else person["titolo"]
        person["altri"].update(forms)
        person["altri"].add(person.pop("titolo"))

    for qid, person in people.items():
        ent = entities[qid]
        label = ent.get("labels", {}).get("it", {}).get("value", "")
        aliases = [a["value"] for a in ent.get("aliases", {}).get("it", [])]
        for form in [label, *aliases]:
            if form and is_full_name(form) and "(" not in form:
                person["altri"].add(form)
        person["altri"].discard(person["nome"])
        fams = [family.get(fid, {}).get("labels", {}).get("it", {}).get("value", "") for fid in claim_ids(ent, "P734")]
        person["cognome"] = guess_surname(person["nome"], [f for f in fams if f])
    return list(people.values())


def rank(people, scanned):
    ranking = []
    for person in people:
        targets = person["link"]
        labels = [lab for s in scanned for t, lab in s["links"] if t in targets and lab]
        full = [person["nome"], *person["altri"]]
        full_re = forms_regex(full)
        mask_re = forms_regex([*full, person["cognome"], *labels, *(DISAMBIG_RE.sub("", t) for t in targets)])
        events = mentions = 0
        for s in scanned:
            linked = any(t in targets for t, _ in s["links"])
            if not linked and not count(full_re, s["plain"]):
                continue
            events += 1
            mentions += count(mask_re, s["plain"])
        if events >= MIN_EVENTS:
            ranking.append({**person, "events": events, "mentions": mentions})
    ranking.sort(key=lambda p: (-p["events"], -p["mentions"], p["nome"].casefold()))
    return ranking


def js_entry(person):
    fields = [f'nome: {json.dumps(person["nome"], ensure_ascii=False)}',
              f'link: {json.dumps(sorted(person["link"]), ensure_ascii=False)}']
    if person["altri"]:
        fields.append(f'altri: {json.dumps(sorted(person["altri"]), ensure_ascii=False)}')
    if person["cognome"]:
        fields.append(f'cognome: {json.dumps(person["cognome"], ensure_ascii=False)}')
    return "{ " + ", ".join(fields) + " }"


def write_page(ranking, archive):
    with open(PAGE, encoding="utf-8") as fh:
        html = fh.read()
    start, stop = html.find(BEGIN), html.find(END)
    if start == -1 or stop == -1 or stop < start:
        sys.exit(f"Marcatori «{BEGIN}» e «{END}» non trovati in {os.path.relpath(PAGE, REPO)}.")
    line_start = html.rfind("\n", 0, start) + 1
    indent = html[line_start:start]
    chosen = ranking[:MAX_WRITTEN]
    lines = [f"{BEGIN} da update_hangman_people.py su {os.path.basename(archive)} ({len(chosen)} persone): non modificare a mano"]
    lines += [f"{js_entry(p)}{',' if i < len(chosen) - 1 else ''}" for i, p in enumerate(chosen)]
    block = ("\n" + indent).join(lines) + "\n" + indent
    html = html[:start] + block + html[stop:]
    with open(PAGE, "w", encoding="utf-8") as fh:
        fh.write(html)
    return len(chosen)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--file", default=ARCHIVE, help="archivio JSON da leggere")
    parser.add_argument("--scrivi", action="store_true", help="aggiorna l'elenco nel gioco")
    parser.add_argument("--mostra", type=int, default=60, help="righe di classifica da stampare")
    args = parser.parse_args()

    scanned = load_events(args.file)
    try:
        people = build_people(scanned)
    except RuntimeError as err:
        print(f"Controllo incompleto, rete o API non raggiungibili: {err}", file=sys.stderr)
        return 2
    ranking = rank(people, scanned)

    print(f"{len(scanned)} schede, {len(people)} persone riconosciute, {len(ranking)} citate in almeno {MIN_EVENTS} schede.\n")
    for i, p in enumerate(ranking[:args.mostra], 1):
        extra = f" (anche: {', '.join(sorted(p['altri']))})" if p["altri"] else ""
        print(f"{i:3}. {p['nome']}: {p['events']} schede, {p['mentions']} menzioni; cognome «{p['cognome'] or '-'}»{extra}")
    if args.scrivi:
        n = write_page(ranking, args.file)
        print(f"\nScritte {n} persone in {os.path.relpath(PAGE, REPO)}.")
    else:
        print("\nNessun file modificato: aggiungi --scrivi per aggiornare l'elenco del gioco.")
    print("Wikidata dice chi è una persona, non chi è protagonista di una scheda: controlla la classifica.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
