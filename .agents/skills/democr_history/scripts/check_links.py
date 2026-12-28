#!/usr/bin/env python3
"""Controllo online dei link degli archivi in data/: wikilink, voci Wikipedia e siti esterni.

Uso: python3 .agents/skills/democr_history/scripts/check_links.py [--redirect] [file.json ...]

Interroga Wikipedia per ogni titolo, quindi non serve alcun elenco di link sbagliati noti.
--redirect elenca anche i reindirizzamenti: il link funziona, ma può portare a un altro argomento.
Un link raggiungibile non prova che la pagina sostenga l'affermazione.
NON VERIFICATO non vuol dire rotto: il sito non risponde o respinge i controlli automatici. Il
documento può essere disponibile: va aperto con un browser.
Uscita: 0 tutto raggiungibile, 1 link rotti, 2 controllo incompleto (rete o limiti dei siti).
"""

import collections
import glob
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
AGENT = {"User-Agent": "Mozilla/5.0 archive-link-check"}
BATCH = 50  # massimo di titoli per richiesta ammesso dall'API di Wikipedia
DEADLINE = time.monotonic() + 240


def collect(paths):
    """Restituisce {(lingua, titolo): eventi} per Wikipedia e {url: eventi} per gli altri siti."""
    wiki, web = collections.defaultdict(set), collections.defaultdict(set)
    for path in paths:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        for section in ("PRE-EVENTI", "EVENTI"):
            for key, ev in data.get(section, {}).items():
                text = ev.get("descrizione", "") + "\n" + ev.get("nel_mondo", "")
                for title in re.findall(r"\[\[([^\]|]+)", text):
                    wiki["it", title.split("#")[0].strip()].add(key)
                urls = re.findall(r"\]\((https?://[^)\s]+)\)", text)
                urls += [u for f in ("fonti", "fonti_nel_mondo") for s in ev.get(f, []) for u in s.values()]
                for url in urls:
                    m = re.match(r"https?://(\w+)(?:\.m)?\.wikipedia\.org/wiki/([^?#]+)", url)
                    if m:
                        wiki[m[1], urllib.parse.unquote(m[2]).replace("_", " ")].add(key)
                    elif url.startswith("http"):
                        web[url].add(key)
    return wiki, web


def query_wikipedia(lang, titles):
    params = {"action": "query", "format": "json", "formatversion": 2, "redirects": 1,
              "prop": "pageprops", "ppprop": "disambiguation", "titles": "|".join(titles)}
    request = urllib.request.Request(f"https://{lang}.wikipedia.org/w/api.php",
                                     urllib.parse.urlencode(params).encode(), AGENT)
    while time.monotonic() < DEADLINE:
        try:
            with urllib.request.urlopen(request, timeout=20) as r:
                return json.load(r).get("query")
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503):
                return None
            wait = e.headers.get("Retry-After", "")
            time.sleep(min(int(wait) if wait.isdigit() else 10, 60) + 1)
        except (OSError, ValueError):
            time.sleep(5)
    return None


def check_wikipedia(wiki):
    broken, redirects, unchecked = [], [], []
    for lang in sorted({l for l, _ in wiki}):
        titles = sorted(t for l, t in wiki if l == lang)
        for i in range(0, len(titles), BATCH):
            batch = titles[i:i + BATCH]
            result = query_wikipedia(lang, batch)
            if not result:
                unchecked += [f"{lang}:{t}" for t in batch]
                continue
            normalized = {n["from"]: n["to"] for n in result.get("normalized", [])}
            moved = {r["from"]: r["to"] for r in result.get("redirects", [])}
            pages = {p["title"]: p for p in result["pages"]}
            for title in batch:
                name = normalized.get(title, title)
                target = moved.get(name, name)
                page = pages.get(target)
                if page is None:
                    unchecked.append(f"{lang}:{title}")
                elif page.get("missing") or page.get("invalid"):
                    broken.append((f"{lang}:{title}", "voce inesistente", wiki[lang, title]))
                elif "disambiguation" in page.get("pageprops", {}):
                    broken.append((f"{lang}:{title}", "pagina di disambiguazione", wiki[lang, title]))
                elif target != name:
                    redirects.append(f"{lang}:{title} -> {target}")
            time.sleep(1)
    return broken, redirects, unchecked


def is_served(url, response):
    """Falso se il sito risponde, ma con una pagina di blocco o di attesa al posto del documento."""
    wants_pdf = urllib.parse.urlparse(url).path.lower().endswith(".pdf")
    return response.status == 200 and not (wants_pdf and response.headers.get_content_type() == "text/html")


def check_host(urls):
    """Verifica in sequenza gli URL di uno stesso sito, per non sovraccaricarlo."""
    out = []
    for url in urls:
        if time.monotonic() > DEADLINE:
            out.append((url, None))
            continue
        try:
            safe = urllib.parse.quote(url.split("#")[0], safe=":/?&=%~+,;@!$'()*")
            with urllib.request.urlopen(urllib.request.Request(safe, headers=AGENT), timeout=15) as r:
                out.append((url, "ok" if is_served(url, r) else None))
        except urllib.error.HTTPError as e:
            out.append((url, f"HTTP {e.code}" if e.code in (404, 410) else None))
        except (OSError, ValueError):
            out.append((url, None))  # rete, certificato o blocco: non prova che il link sia morto
        time.sleep(0.2)
    return out


def main():
    args = sys.argv[1:]
    paths = [a for a in args if a != "--redirect"] or sorted(glob.glob(os.path.join(REPO, "data", "*.json")))
    wiki, web = collect(paths)
    hosts = collections.defaultdict(list)
    for url in sorted(web):
        hosts[urllib.parse.urlparse(url).netloc].append(url)
    with ThreadPoolExecutor(8) as pool:
        wiki_job = pool.submit(check_wikipedia, wiki)
        web_results = [r for group in pool.map(check_host, hosts.values()) for r in group]
        broken, redirects, unchecked = wiki_job.result()
    broken += [(u, s, web[u]) for u, s in web_results if s not in ("ok", None)]
    unchecked += [u for u, s in web_results if s is None]

    for link, why, events in broken:
        print(f"ROTTO  {link}: {why}\n       in: {'; '.join(sorted(e[:60] for e in events))}")
    for link in unchecked:
        print(f"NON VERIFICATO (da aprire con un browser)  {link}")
    if "--redirect" in args:
        for line in redirects:
            print(f"REDIRECT  {line}")
    print(f"{len(wiki)} voci Wikipedia e {len(web)} siti: {len(broken)} rotti, "
          f"{len(unchecked)} non verificati, {len(redirects)} reindirizzamenti.")
    return 1 if broken else 2 if unchecked else 0


if __name__ == "__main__":
    sys.exit(main())
