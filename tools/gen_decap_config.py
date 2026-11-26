#!/usr/bin/env python3
"""
Generates admin/config.yml — the Decap CMS configuration.

Decap reads this and builds an editing UI from it. Because our content is
structured (menus are lists of items with a price), we can give the client a
proper form: "Espresso — price [$2.00]" rather than a raw JSON blob.

Collections generated:
  - one per business, with fields derived from its actual data shape
  - menu items exposed as a repeatable list with name / description / price
  - room rates and product catalogs handled the same way

Run:  python3 tools/gen_decap_config.py
"""
import json
import os
import sys

sys.dont_write_bytecode = True

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
SITES_DIR = os.path.join(ROOT, "content", "sites")
ADMIN_DIR = os.path.join(ROOT, "admin")

sys.path.insert(0, os.path.join(ROOT, "_source"))
from content_io import REGISTRY, load_site, walk_prices  # noqa: E402

# which list-of-items key each site kind uses for priced things
PRICED_LISTS = ["panels", "products", "rooms", "services_list", "packages"]

KINDS = {
    "restaurant": "restaurant",
    "hotel": "hotel",
    "beauty": "retail",
    "spa": "spa",
    "pharmacy": "pharmacy",
    "corporate": "corporate",
}


def field(key, value, label=None):
    """Map a python value to a Decap field definition."""
    label = label or key.replace("_", " ").capitalize()
    if isinstance(value, bool):
        return {"label": label, "name": key, "widget": "boolean", "required": False}
    if isinstance(value, (int, float)):
        return {"label": label, "name": key, "widget": "number", "required": False}
    if isinstance(value, str):
        widget = "text"
        if len(value) > 120:
            widget = "text"
        if key in ("desc", "tagline", "footer_about", "hero_sub", "visit_note", "booking_note", "wa_msg"):
            widget = "text"
        return {"label": label, "name": key, "widget": widget, "required": False}
    return None


def item_fields(sample):
    """Fields for one repeatable item (menu item, product, room)."""
    out = []
    for k, v in sample.items():
        if k in ("id",):
            out.append({"label": "ID (don't change)", "name": k, "widget": "string"})
        elif k == "price":
            out.append({"label": "Price", "name": k, "widget": "string",
                        "hint": "Include the currency symbol, e.g. $3.50"})
        elif k == "img":
            out.append({"label": "Image filename", "name": k, "widget": "string",
                        "required": False, "hint": "e.g. g2.webp — must already exist in img/"})
        elif isinstance(v, str):
            out.append({"label": k.replace("_", " ").capitalize(), "name": k,
                        "widget": "string", "required": False})
        elif isinstance(v, (int, float)) and not isinstance(v, bool):
            out.append({"label": k.replace("_", " ").capitalize(), "name": k,
                        "widget": "number", "required": False})
    return out


def collection_for(slug):
    data, kind = load_site(slug)
    name = data.get("name", slug)
    slugify = slug

    fields = [
        {"label": "Business name", "name": "name", "widget": "string"},
        {"label": "Tagline", "name": "tagline", "widget": "string", "required": False},
        {"label": "Phone (as displayed)", "name": "phone", "widget": "string"},
        {"label": "Phone for click-to-call", "name": "phone_tel", "widget": "string",
         "hint": "Digits only with country code, e.g. +231776098216 — this is what the Call button dials"},
        {"label": "WhatsApp number", "name": "wa", "widget": "string",
         "hint": "Digits only, country code first, no plus. e.g. 231776098216"},
        {"label": "Opening hours", "name": "hours_short", "widget": "string", "required": False},
        {"label": "Short intro", "name": "footer_about", "widget": "text", "required": False},
    ]

    # priced repeatables
    for list_key in PRICED_LISTS:
        val = data.get(list_key)
        if isinstance(val, list) and val and isinstance(val[0], dict):
            if "items" in val[0] and isinstance(val[0]["items"], list):
                # panels -> nested menu sections
                fields.append({
                    "label": "Menu sections",
                    "name": list_key,
                    "widget": "list",
                    "collapsed": False,
                    "summary": "{{fields.label}}",
                    "fields": [
                        {"label": "Section ID (don't change)", "name": "id", "widget": "string"},
                        {"label": "Section name", "name": "label", "widget": "string"},
                        {
                            "label": "Items",
                            "name": "items",
                            "widget": "list",
                            "summary": "{{fields.name}} — {{fields.price}}",
                            "fields": item_fields(val[0]["items"][0]),
                        },
                    ],
                })
            elif "price" in val[0]:
                label = {
                    "products": "Products",
                    "rooms": "Rooms & rates",
                    "services_list": "Services & prices",
                    "packages": "Packages",
                }.get(list_key, list_key.replace("_", " ").capitalize())
                fields.append({
                    "label": label,
                    "name": list_key,
                    "widget": "list",
                    "summary": "{{fields.name}} — {{fields.price}}",
                    "fields": item_fields(val[0]),
                })

    # gallery
    if isinstance(data.get("gallery"), list):
        fields.append({
            "label": "Gallery image filenames",
            "name": "gallery",
            "widget": "list",
            "required": False,
            "field": {"label": "Filename", "name": "img", "widget": "string"},
            "hint": "e.g. g1.webp — files live in the site's img/ folder",
        })

    return {
        "name": name,
        "label": f"{name}  ({KINDS.get(kind,'site')})",
        "folder": "content/sites",
        "create": False,
        "delete": False,
        "extension": "json",
        "format": "json",
        "identifier_field": "name",
        "files": [
            {"name": slugify, "label": name, "file": f"content/sites/{slug}.json"
             if False else f"content/sites/{slug}.json",
             "fields": [{"label": "Site data", "name": "data", "widget": "object", "fields": fields}]}
        ],
        "_note": "files-collection; folder-based collection below is the working form",
    }


def build_config():
    # Decap works best with a folder collection + a single 'data' object per file.
    # But our items are nested lists; Decap's list widget handles that fine.
    collections = []
    for slug in REGISTRY:
        data, kind = load_site(slug)
        fields = collection_for(slug)["files"][0]["fields"][0]["fields"]
        collections.append({
            "name": slug,
            "label": data.get("name", slug),
            "folder": f"content/sites",
            "create": False,
            "delete": False,
            "extension": "json",
            "format": "json",
            "filter": {"field": "slug", "value": slug},
            "files": [
                {"name": "data", "label": data.get("name", slug), "file": f"content/sites/{slug}.json",
                 "fields": [{"label": "Site details", "name": "data", "widget": "object", "fields": fields}]}
            ],
        })

    config = {
        "backend": {
            "name": "github",
            "repo": "yarvoe/monrovia-portfolio",
            "branch": "main",
            "base_url": "https://api.netlify.com",
            "auth_endpoint": "auth",
            "commit_messages": {
                "create": "CMS: create {{collection}} “{{slug}}”",
                "update": "CMS: update {{collection}} “{{slug}}”",
                "delete": "CMS: delete {{collection}} “{{slug}}”",
            },
        },
        "media_folder": "content/uploads",
        "public_folder": "/content/uploads",
        "site_url": "https://monrovia-portfolio.vercel.app",
        "display_url": "https://monrovia-portfolio.vercel.app",
        "logo_url": "https://monrovia-portfolio.vercel.app/showcase/img/kaldis/hero.webp",
        "collections": collections,
    }
    return config


def write():
    os.makedirs(ADMIN_DIR, exist_ok=True)
    cfg = build_config()
    out = os.path.join(ADMIN_DIR, "config.yml")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)
    print(f"wrote {out}")
    print(f"  backend : {cfg['backend']['repo']} ({cfg['backend']['branch']})")
    print(f"  collections: {len(cfg['collections'])}")
    for c in cfg["collections"]:
        n = len(c["files"][0]["fields"][0]["fields"])
        print(f"    - {c['label']:26} {n} fields")
    return out


if __name__ == "__main__":
    write()
