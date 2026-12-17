#!/usr/bin/env python3
"""
Script di validazione storiografica, strutturale e documentale per gli archivi JSON di Guazzabuglio Politico.
Uso:
  python3 .agents/skills/democr_history/scripts/validate_archive.py [percorso_json]
Se non viene specificato alcun file, valida tutti i file .json nella cartella data/.
"""

import glob
import json
import os
import re
import sys

DEFAULT_CATEGORIES = {
    "politico",
    "servizi_segreti",
    "mafia",
    "gruppi_terroristici",
    "massoneria",
    "clero",
    "re",
}

KNOWN_BAD_WIKILINKS = {
    "Lodo Moro": "Usa [[Lodo Moro (1979)|Lodo Moro]] (pagina di disambiguazione)",
    "Rete (partito politico)": "Usa [[La Rete (partito politico)|La Rete]]",
    "Operazione Blue Moon": "Voce inesistente su it.wiki; usa [[Operazione Chaos|Operazione Blue Moon]]",
    "Servizio informazioni forze armate": "Usa [[SIFAR]]",
    "E (periodico)": "Usa [[È (quotidiano)|«È»]]",
    "Avanguardia Nazionale (1970)": "Usa [[Avanguardia nazionale]]",
    "Banda Giuliano": "Usa [[Salvatore Giuliano|banda Giuliano]]",
}

POV_RED_FLAGS = [
    r"\borribil[ei]\b",
    r"\bspietat[oaie]\b",
    r"\bmostruos[oaie]\b",
    r"\bagghiacciant[ei]\b",
    r"\bscandalos[oaie]\b",
]


def validate_documents_folder(repo_root):
    errors = []
    docs_dir = os.path.join(repo_root, "Documents")
    if not os.path.isdir(docs_dir):
        errors.append("Cartella Documents/ non trovata nella radice del repository.")
        return errors, set()

    files = set(os.listdir(docs_dir))
    for fname in sorted(files):
        if "(" in fname or ")" in fname or " " in fname:
            errors.append(
                f"[Documents/] Nome file non conforme (contiene spazi o parentesi che rompono i link Markdown): '{fname}'"
            )
    return errors, files


def validate_text_prose(text, field_label, prefix, docs_on_disk, errors, warnings, min_words=30):
    word_count = len(text.split())
    if word_count < min_words:
        warnings.append(f"{prefix} Campo '{field_label}' molto breve ({word_count} parole; consigliate >= {min_words}).")

    if text.count("[[") != text.count("]]"):
        errors.append(f"{prefix} Parentesi Wikilink [[...]] non bilanciate in '{field_label}'.")

    for wl in re.findall(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]", text):
        wl_clean = wl.strip()
        if wl_clean in KNOWN_BAD_WIKILINKS:
            errors.append(
                f"{prefix} Wikilink errato o disambiguo '[[{wl_clean}]]' in '{field_label}': {KNOWN_BAD_WIKILINKS[wl_clean]}"
            )

    for md_label, md_url in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", text):
        url_clean = md_url.strip()
        if url_clean.startswith("Documents/"):
            doc_name = url_clean.replace("Documents/", "", 1)
            if doc_name not in docs_on_disk:
                errors.append(
                    f"{prefix} Link Markdown in '{field_label}' a documento inesistente in Documents/: '{url_clean}'"
                )

    for rf in POV_RED_FLAGS:
        if re.search(rf, text, flags=re.IGNORECASE):
            warnings.append(f"{prefix} Possibile aggettivo non neutrale (NPOV) in '{field_label}' rilevato da pattern '{rf}'.")

    if re.search(r"(it\.wikipedia\.org|strano\.net|\bstrano\s+network\b|\bvoce\s+wikipedia\b|\bvoci\s+di\s+wikipedia\b)", text, flags=re.IGNORECASE):
        errors.append(
            f"{prefix} Citazione esplicita di Wikipedia o Strano Network nella prosa di '{field_label}' (usare [[Wikilink]] nel testo e inserire Wikipedia/Strano Network solo nelle fonti)."
        )


def validate_fonti_list(fonti, field_label, prefix, docs_on_disk, errors, warnings, allow_empty=False):
    if not isinstance(fonti, list) or not fonti:
        if not allow_empty:
            warnings.append(f"{prefix} Nessuna fonte in '{field_label}'.")
        return
    for f_item in fonti:
        if not isinstance(f_item, dict) or not f_item:
            errors.append(f"{prefix} Elemento in '{field_label}' non valido: {f_item!r}")
            continue
        for f_label, f_url in f_item.items():
            f_label_s = str(f_label).strip()
            f_url_s = str(f_url).strip()
            if not f_label_s or not f_url_s:
                errors.append(f"{prefix} Fonte in '{field_label}' con etichetta o URL vuoto: {f_item!r}")
            elif f_url_s.startswith("Documents/"):
                doc_name = f_url_s.replace("Documents/", "", 1)
                if doc_name not in docs_on_disk:
                    errors.append(
                        f"{prefix} Fonte locale in '{field_label}' punta a file inesistente in Documents/: '{f_url_s}'"
                    )


def validate_json_file(path, repo_root, docs_on_disk, require_nel_mondo=False):
    errors = []
    warnings = []
    total_events = 0
    nel_mondo_count = 0

    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        return [f"[{path}] Errore di parsing JSON: {e}"], [], 0, 0

    if not isinstance(data, dict):
        return [f"[{path}] La radice del JSON deve essere un oggetto."], [], 0, 0

    allowed_cats = set(DEFAULT_CATEGORIES)
    custom_cats = data.get("CATEGORIE") or data.get("categorie")
    if isinstance(custom_cats, list):
        for c in custom_cats:
            if isinstance(c, dict) and c.get("id"):
                allowed_cats.add(str(c["id"]).strip())

    sections = []
    if isinstance(data.get("PRE-EVENTI"), dict):
        sections.append(("PRE-EVENTI", data["PRE-EVENTI"]))
    if isinstance(data.get("EVENTI"), dict):
        sections.append(("EVENTI", data["EVENTI"]))

    if not sections:
        errors.append(f"[{path}] Nessuna sezione 'PRE-EVENTI' o 'EVENTI' valida trovata.")
        return errors, warnings, 0, 0

    date_pattern = re.compile(r"^$|^\d{4}(-\d{2}(-\d{2})?)?$")

    for sec_name, sec_dict in sections:
        for key, ev in sec_dict.items():
            if not isinstance(ev, dict):
                errors.append(f"[{sec_name}] '{key}' non è un oggetto valido.")
                continue

            total_events += 1
            prefix = f"[{sec_name} -> '{key[:45]}']"
            titolo = str(ev.get("titolo", "")).strip()
            anno = ev.get("anno")
            data_str = str(ev.get("data", "")).strip()
            desc = str(ev.get("descrizione", "")).strip()
            cats = ev.get("categorie", [])
            fonti = ev.get("fonti", [])
            nel_mondo = ev.get("nel_mondo")
            fonti_nel_mondo = ev.get("fonti_nel_mondo")

            # 1. Titolo e coerenza chiave
            if not titolo:
                errors.append(f"{prefix} Campo 'titolo' mancante o vuoto.")
            elif titolo != key:
                warnings.append(f"{prefix} La chiave JSON ('{key}') differisce da 'titolo' ('{titolo}').")
            if len(titolo) > 120:
                warnings.append(f"{prefix} Titolo troppo lungo ({len(titolo)} caratteri, max consigliato 120).")
            if titolo.endswith("..."):
                warnings.append(f"{prefix} Il titolo sembra troncato con '...'.")

            # 2. Anno e Data
            if not isinstance(anno, int) or isinstance(anno, bool) or not (1700 <= anno <= 2100):
                errors.append(f"{prefix} Campo 'anno' non valido: {anno!r}.")
            if not date_pattern.match(data_str):
                errors.append(f"{prefix} Campo 'data' non in formato ISO YYYY-MM-DD: '{data_str}'.")
            elif data_str and isinstance(anno, int) and not data_str.startswith(str(anno)):
                warnings.append(f"{prefix} L'anno in 'data' ('{data_str}') non coincide con 'anno' ({anno}).")

            # 3. Categorie
            if not isinstance(cats, list) or not cats:
                warnings.append(f"{prefix} Nessuna categoria assegnata.")
            else:
                if len(cats) != len(set(cats)):
                    errors.append(f"{prefix} Categorie duplicate in {cats}.")
                for c in cats:
                    if c not in allowed_cats:
                        errors.append(f"{prefix} Categoria non riconosciuta: '{c}'.")

            # 4. Descrizione, bilanciamento link e Wikilink
            if not desc:
                errors.append(f"{prefix} Campo 'descrizione' mancante o vuoto.")
            else:
                validate_text_prose(desc, "descrizione", prefix, docs_on_disk, errors, warnings, min_words=30)

            # 5. Fonti
            validate_fonti_list(fonti, "fonti", prefix, docs_on_disk, errors, warnings, allow_empty=False)

            # 6. Nel Mondo e Fonti Nel Mondo
            nel_mondo_str = nel_mondo.strip() if isinstance(nel_mondo, str) else ""
            if nel_mondo is not None and not isinstance(nel_mondo, str):
                errors.append(f"{prefix} Campo 'nel_mondo' deve essere una stringa.")
            elif nel_mondo_str:
                nel_mondo_count += 1
                validate_text_prose(nel_mondo_str, "nel_mondo", prefix, docs_on_disk, errors, warnings, min_words=25)
            elif require_nel_mondo:
                errors.append(f"{prefix} Campo 'nel_mondo' mancante o vuoto (--require-nel-mondo attivo).")

            if fonti_nel_mondo is not None:
                validate_fonti_list(fonti_nel_mondo, "fonti_nel_mondo", prefix, docs_on_disk, errors, warnings, allow_empty=True)

    return errors, warnings, total_events, nel_mondo_count


def main():
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
    args = sys.argv[1:]
    require_nel_mondo = False
    if "--require-nel-mondo" in args:
        require_nel_mondo = True
        args = [a for a in args if a != "--require-nel-mondo"]
    targets = args if args else sorted(glob.glob(os.path.join(repo_root, "data", "*.json")))

    doc_errors, docs_on_disk = validate_documents_folder(repo_root)
    total_errors = list(doc_errors)
    total_warnings = []
    grand_total_events = 0
    grand_nel_mondo = 0

    for path in targets:
        errs, warns, ev_count, nm_count = validate_json_file(path, repo_root, docs_on_disk, require_nel_mondo=require_nel_mondo)
        total_errors.extend(errs)
        total_warnings.extend(warns)
        grand_total_events += ev_count
        grand_nel_mondo += nm_count

    print(f"=== VALIDAZIONE ARCHIVIO ({len(targets)} file JSON, {len(docs_on_disk)} PDF in Documents/) ===")
    print(f"Copertura 'nel_mondo': {grand_nel_mondo}/{grand_total_events} eventi")
    if total_warnings:
        print(f"\nAvvisi ({len(total_warnings)}):")
        for w in total_warnings[:25]:
            print(f"  [WARN] {w}")
        if len(total_warnings) > 25:
            print(f"  ... e altri {len(total_warnings) - 25} avvisi.")

    if total_errors:
        print(f"\nERRORI CRITICI ({len(total_errors)}):")
        for e in total_errors:
            print(f"  [ERR]  {e}")
        sys.exit(1)

    print("\n[OK] Tutti i controlli strutturali, documentali e sui link sono stati superati (0 errori critici).")
    sys.exit(0)


if __name__ == "__main__":
    main()
