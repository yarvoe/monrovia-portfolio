# -*- coding: utf-8 -*-
"""
Content loader — the seam between Decap CMS and the build.

Order of precedence:
  1. content/sites/<slug>.json   <- Decap CMS writes here
  2. content_*.py                <- fallback / original source

This means: if a business edits their menu in Decap, the next build picks it up
with no Python changes. If the JSON is missing or corrupt, the site still builds
from the Python source, so a bad CMS edit can never produce a blank page.
"""
import json
import os
import sys

sys.dont_write_bytecode = True

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
SITES_DIR = os.path.join(ROOT, "content", "sites")

_cache = {}


def load(slug, fallback):
    """Return the site dict: JSON if present, else the Python fallback."""
    if slug in _cache:
        return _cache[slug]

    path = os.path.join(SITES_DIR, f"{slug}.json")
    if os.path.exists(path):
        try:
            with open(path, encoding="utf-8") as f:
                payload = json.load(f)
            data = payload.get("data", payload)
            if not isinstance(data, dict) or "folder" not in data:
                raise ValueError("json missing required keys")
            _cache[slug] = data
            return data
        except Exception as e:
            print(f"  ! {slug}.json unreadable ({e}) — using python source",
                  file=sys.stderr)

    _cache[slug] = fallback
    return fallback


def source_of(slug):
    """Which source is actually in play? Useful for build output."""
    return "json" if os.path.exists(os.path.join(SITES_DIR, f"{slug}.json")) else "python"
