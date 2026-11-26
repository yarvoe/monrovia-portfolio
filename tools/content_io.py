#!/usr/bin/env python3
"""
Content harness — the handover layer.

WHY THIS EXISTS
---------------
The sites are built from Python dicts (content_a/b/c.py), which is fine for
an agency but useless to a cafe owner who wants to change the price of a
latte at 9pm on a Friday.

This tool gives three ways to edit, in ascending order of technical skill:

   1. PRICE SHEET (csv)     -- the client edits prices in Excel / Google
                               Sheets, we re-import. No code at all.
   2. ADMIN PAGE (html)     -- a single self-contained page they can open on
                               a phone, change prices, and copy the result.
   3. PYTHON                -- what we have now; stays the source of truth.

The JSON content files written here are also the artefact a future CMS
(Sanity, Decap, Directus) would read — so migrating later is a data move,
not a rebuild.

USAGE
-----
    python3 tools/content_io.py export            # python -> content/*.json + price-sheet.csv
    python3 tools/content_io.py import            # content/*.json -> python (rebuild-ready)
    python3 tools/content_io.py admin <slug>      # build admin.html for one site
    python3 tools/content_io.py prices            # csv of every price, all sites
"""
import csv
import json
import os
import sys

sys.dont_write_bytecode = True  # stale __pycache__ = stale prices

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
SRC = os.path.join(ROOT, "_source")
CONTENT_DIR = os.path.join(ROOT, "content")
SITES_DIR = os.path.join(CONTENT_DIR, "sites")

sys.path.insert(0, SRC)

# Which module holds which site, and which renderer builds it.
REGISTRY = {
    "kaldis-koffee":         ("content_a", "KALDIS",     "restaurant"),
    "oporto-grill":          ("content_a", "OPORTO",     "restaurant"),
    "authentic-taste":       ("content_a", "AUTHENTIC",  "restaurant"),
    "terracotta":            ("content_a", "TERRACOTTA", "restaurant"),
    "afrilodge":             ("content_a", "AFRILODGE",  "hotel"),
    "diana-hotel":           ("content_a", "DIANA",      "hotel"),
    "glow-salon-spa":        ("content_b", "GLOW",       "beauty"),
    "mas-beauty-hair":       ("content_b", "MAS",        "beauty"),
    "upstyle-concept":       ("content_b", "UPSTYLE",    "beauty"),
    "pamper-palace-spa":     ("content_b", "PAMPER",     "spa"),
    "lucky-pharmacy":        ("content_c", "LUCKY",      "pharmacy"),
    "shine-pharmaceuticals": ("content_c", "SHINE",      "pharmacy"),
    "tripologic-mining":     ("content_c", "TRIPOLOGIC", "corporate"),
    "ipcll":                 ("content_c", "IPCLL",      "corporate"),
}


def load_site(slug):
    mod_name, attr, kind = REGISTRY[slug]
    mod = __import__(mod_name)
    return getattr(mod, attr), kind


def all_sites():
    for slug in REGISTRY:
        data, kind = load_site(slug)
        yield slug, data, kind


# ------------------------------------------------------------------ prices
def walk_prices(obj, path=""):
    """Yield (path, container, key, value) for every dict entry keyed 'price'."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            p = f"{path}.{k}" if path else k
            if k == "price" and isinstance(v, (str, int, float)) and not isinstance(v, bool):
                yield p, obj, k, v
            else:
                yield from walk_prices(v, p)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk_prices(v, f"{path}[{i}]")


def cmd_prices():
    """Flat CSV of every price across every site — the client-facing sheet."""
    out = os.path.join(CONTENT_DIR, "PRICE-SHEET.csv")
    os.makedirs(CONTENT_DIR, exist_ok=True)
    rows = []
    for slug, data, kind in all_sites():
        for path, _, _, val in walk_prices(data):
            # find a human label near the price
            label = ""
            parts = path.split(".")
            if len(parts) >= 2:
                parent_path = ".".join(parts[:-1])
                parent = data
                try:
                    for seg in parts[:-1]:
                        if "[" in seg:
                            name, idx = seg.rstrip("]").split("[")
                            parent = parent[name][int(idx)]
                        else:
                            parent = parent[seg]
                    label = parent.get("name") or parent.get("label") or parent.get("title") or ""
                except Exception:
                    label = ""
            rows.append({
                "business": data.get("name", slug),
                "slug": slug,
                "item": label,
                "where": path,
                "price": val,
                "new_price": "",
            })
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["business", "slug", "item", "where", "price", "new_price"])
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {out}  ({len(rows)} prices across {len(REGISTRY)} sites)")
    return rows


def cmd_export():
    os.makedirs(SITES_DIR, exist_ok=True)
    for slug, data, kind in all_sites():
        path = os.path.join(SITES_DIR, f"{slug}.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"slug": slug, "kind": kind, "data": data},
                      f, ensure_ascii=False, indent=2)
        print("  exported", slug)
    print(f"\n{len(REGISTRY)} JSON files -> {SITES_DIR}")
    cmd_prices()


def cmd_import():
    """Apply edited JSON back onto the python modules and rebuild."""
    changed = 0
    for slug, data, kind in all_sites():
        path = os.path.join(SITES_DIR, f"{slug}.json")
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            edited = json.load(f)["data"]
        mod_name, attr, _ = REGISTRY[slug]
        mod = __import__(mod_name)
        live = getattr(mod, attr)
        if live != edited:
            changed += 1
            print(f"  {slug}: differs from python source")
    if changed:
        print(f"\n{changed} site(s) have edits. Rewriting the python modules is")
        print("deliberately NOT automatic — it would reformat the whole file.")
        print("Apply edits by re-running tools/apply_edits.py, or edit")
        print("content_*.py directly for structural changes.")
    else:
        print("no differences — python source is already up to date")


# ------------------------------------------------------------------ admin
def cmd_admin(slug):
    """Render content/admin-template.html with this site's data injected."""
    data, kind = load_site(slug)
    paths = [p for p, _, _, _ in walk_prices(data)]
    accent = (data.get("theme") or {}).get("accent", "#0E7C5A")
    tpl_path = os.path.join(TOOLS, "admin-template.html")
    with open(tpl_path, encoding="utf-8") as f:
        tpl = f.read()
    html = (tpl
            .replace("__NAME__", data.get("name", slug))
            .replace("__ACCENT__", accent)
            .replace("__PAYLOAD__", json.dumps(data, ensure_ascii=False))
            .replace("__PATHS__", json.dumps(paths, ensure_ascii=False)))
    os.makedirs(CONTENT_DIR, exist_ok=True)
    out = os.path.join(CONTENT_DIR, f"edit-{slug}.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"wrote {out}  ({len(paths)} editable prices)")
    return out


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    cmd = sys.argv[1]
    if cmd == "prices":
        cmd_prices()
    elif cmd == "export":
        cmd_export()
    elif cmd == "import":
        cmd_import()
    elif cmd == "admin":
        slug = sys.argv[2] if len(sys.argv) > 2 else "kaldis-koffee"
        cmd_admin(slug)
    elif cmd == "admin-all":
        for s in REGISTRY:
            cmd_admin(s)
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
