# -*- coding: utf-8 -*-
# Never cache bytecode: a stale __pycache__ silently serves OLD prices.
# This bit us once — editing content_a.py appeared to do nothing.
import sys
sys.dont_write_bytecode = True

import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lib import page
import content_a as A
import content_b as B
import content_c as C
from loader import load, source_of
from _render_a import render_restaurant
from _render_b import render_hotel, render_beauty, render_spa, render_pharmacy, render_corporate

def run(name, b, body_fn, css_extra="", js_catalog=None):
    body = body_fn()
    out = page(b, body, css_extra, js_catalog)
    print("  built", name, "->", out)

# ---------- cafes & restaurants ----------
run("Kaldi's Koffee", load("kaldis-koffee", A.KALDIS), lambda: render_restaurant(load("kaldis-koffee", A.KALDIS), "cafe"),
    css_extra=".board{--board-bg:#252a23;--board-ink:#f6efe0}")

run("Oporto Grill", load("oporto-grill", A.OPORTO), lambda: render_restaurant(load("oporto-grill", A.OPORTO), "latin"))

run("Authentic Taste", load("authentic-taste", A.AUTHENTIC), lambda: render_restaurant(load("authentic-taste", A.AUTHENTIC), "liberian"))

run("Terracotta", load("terracotta", A.TERRACOTTA), lambda: render_restaurant(load("terracotta", A.TERRACOTTA), "terracotta"),
    css_extra=".board{--board-bg:#31221a;--board-ink:#f6e8d8}")

# ---------- hotels ----------
run("Afrilodge", load("afrilodge", A.AFRILODGE), lambda: render_hotel(load("afrilodge", A.AFRILODGE), "lodge"))
run("Diana Hotel", load("diana-hotel", A.DIANA), lambda: render_hotel(load("diana-hotel", A.DIANA), "diana"))

# ---------- beauty ----------
run("Glow Salon & Spa", load("glow-salon-spa", B.GLOW), lambda: render_beauty(load("glow-salon-spa", B.GLOW), "glow"))
run("Màs Beauty & Hair", load("mas-beauty-hair", B.MAS), lambda: render_beauty(load("mas-beauty-hair", B.MAS), "mas"),
    js_catalog={p["id"]: {"name": p["name"], "price": p["price"], "img": "img/" + p["img"]} for p in load("mas-beauty-hair", B.MAS)["products"]})

# ---------- retail ----------
run("UpStyle Concept Store", load("upstyle-concept", B.UPSTYLE), lambda: render_beauty(load("upstyle-concept", B.UPSTYLE), "upstyle"),
    js_catalog={p["id"]: {"name": p["name"], "price": p["price"], "img": "img/" + p["img"]} for p in load("upstyle-concept", B.UPSTYLE)["products"]})

# ---------- spa ----------
run("Pamper Palace Spa", load("pamper-palace-spa", B.PAMPER), lambda: render_spa(load("pamper-palace-spa", B.PAMPER)))

# ---------- pharmacies ----------
run("Lucky Pharmacy", load("lucky-pharmacy", C.LUCKY), lambda: render_pharmacy(load("lucky-pharmacy", C.LUCKY), "lucky"))
run("Shine Pharmaceuticals", load("shine-pharmaceuticals", C.SHINE), lambda: render_pharmacy(load("shine-pharmaceuticals", C.SHINE), "shine"))

# ---------- corporate ----------
run("Tripologic Mining", load("tripologic-mining", C.TRIPOLOGIC), lambda: render_corporate(load("tripologic-mining", C.TRIPOLOGIC), "mining"))
run("IPCLL", load("ipcll", C.IPCLL), lambda: render_corporate(load("ipcll", C.IPCLL), "ipcll"))

print("ALL DONE")
