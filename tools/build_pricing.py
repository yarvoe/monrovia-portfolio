#!/usr/bin/env python3
"""
Builds the AIDTECH Liberia pricing workbook.

Prices are tiered by what each site actually contains (carts, forms,
galleries, catalogs) — not guessed. Source of complexity: monrovia-sites/*.
"""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

ROOT = "/home/user/monrovia-sites"

# ---------------------------------------------------------------- data
# tier: 1 = simple one-pager, 2 = gallery/booking, 3 = commerce or B2B portal
SITES = [
    # name, slug, tier, go_live, content_day, care, gbp, what_they_buy, why
    ("Kaldi's Koffee", "kaldis-koffee", 1, 150, 60, 15, 50,
     "Mobile menu + WhatsApp pre-orders",
     "Single-location cafe. Menu, hours, photos, one order button. Fastest to hand over."),
    ("Oporto Grill", "oporto-grill", 1, 175, 60, 15, 60,
     "Menu, event bookings, lounge hire",
     "Bar & grill with events. Slightly higher — menus change seasonally, event enquiry flow."),
    ("Authentic Taste", "authentic-taste", 1, 150, 60, 15, 50,
     "Digital menu + catering enquiry",
     "Liberian restaurant. Menu + catering form. Same shape as Kaldi's."),
    ("Terracotta Bar & Restaurant", "terracotta", 1, 175, 60, 15, 60,
     "Daily menu + reservations",
     "Menu rotates daily — needs a quick-edit habit, so price in the care plan conversation."),
    ("Lucky Pharmacy", "lucky-pharmacy", 1, 200, 60, 20, 60,
     "24-hour visibility + WhatsApp orders",
     "24-hour pharmacy. The value is being findable at 2am. Cheap site, high perceived value."),
    ("Glow Salon & Spa", "glow-salon-spa", 2, 225, 75, 20, 60,
     "Price list + appointment slots",
     "Published price list and booking. 5.0 rating is the sales asset — put reviews front."),
    ("Màs Beauty & Hair", "mas-beauty-hair", 3, 300, 90, 25, 70,
     "Shop + salon booking in one flow",
     "Product catalog AND salon services. Two buyer journeys in one site."),
    ("UpStyle Concept Store", "upstyle-concept", 3, 350, 90, 25, 70,
     "Lookbook + Mobile Money checkout",
     "Full cart with MoMo checkout, 14 product images. Most build work of the retail sites."),
    ("Pamper Palace Spa", "pamper-palace-spa", 2, 250, 75, 20, 70,
     "Treatment packages + booking",
     "Packages are the product, not single treatments. Package builder + booking."),
    ("Afrilodge", "afrilodge", 2, 300, 90, 25, 70,
     "Room gallery + WhatsApp booking",
     "Three room tiers with rates. Photos must be genuinely good — budget a content day."),
    ("Diana Hotel", "diana-hotel", 2, 325, 90, 25, 70,
     "Rooms + RIA shuttle booking",
     "Rooms plus airport shuttle. Two booking flows, 10 WhatsApp entry points."),
    ("Shine Pharmaceuticals", "shine-pharmaceuticals", 3, 450, 100, 30, 60,
     "Wholesale catalog + quotation workflow",
     "B2B. Buyer needs to request a quote, not buy. Portal shape, no cart."),
    ("IPCLL", "ipcll", 3, 500, 100, 30, 60,
     "Tender profile + case portfolio",
     "Engineering/procurement. The site is a credibility document for tender committees."),
    ("Tripologic Mining", "tripologic-mining", 3, 500, 100, 30, 60,
     "Redesign of existing WP site + compliance profile",
     "Already has a WordPress site. Price covers migration and a real compliance/licence page."),
]

TIERS = {
    1: ("Tier 1 — Simple", "$150 – $200", "One-pager: menu/services, hours, photos, WhatsApp CTA. Half a day of work."),
    2: ("Tier 2 — Gallery & booking", "$200 – $325", "Multi-section: galleries, room/treatment tiers, booking or reservation flow."),
    3: ("Tier 3 — Commerce / B2B", "$300 – $500", "Cart with Mobile Money, product catalog, or a tender/quotation portal."),
}

ADDONS = [
    ("Content day (on site)", "$50 – $100", "Half day: your photos, real menu/prices, staff sign-off. Strongly recommended."),
    ("Care plan", "$10 – $30 / month", "Hosting, edits, menu/hours updates, uptime checks. Where recurring revenue lives."),
    ("Google Business Profile", "$40 – $80", "Photos, categories, services, review prompts. Usually the highest ROI item."),
    ("Logo cleanup", "$30 – $60", "If they only have a blurry Facebook avatar. Cheap add, high perceived value."),
    ("Extra language (French)", "$60 – $100", "Useful for NGO/regional clients. Not built yet — quote only if asked."),
    ("Rush (under 5 days)", "+25%", "Only if they push for speed. Protects your time."),
]

# ---------------------------------------------------------------- style
INK = "1A1A18"
ACCENT = "0E7C5A"
GREEN = "E8F3EE"
GREY = "F4F3F0"
WHITE = "FFFFFF"
AMBER = "FFF4E0"

H = Font(bold=True, color=WHITE, size=11)
H_TITLE = Font(bold=True, size=16, color=INK)
SUB = Font(size=10, color="5F5B55")
BOLD = Font(bold=True, size=10)
BODY = Font(size=10)
MONEY = Font(bold=True, size=10, color=ACCENT)

thin = Side(style="thin", color="D8D5CE")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)


def sheet_head(ws, title, sub):
    ws["A1"] = title
    ws["A1"].font = H_TITLE
    ws["A2"] = sub
    ws["A2"].font = SUB
    ws.row_dimensions[1].height = 24


def header_row(ws, row, labels, widths=None):
    for i, lab in enumerate(labels, 1):
        c = ws.cell(row=row, column=i, value=lab)
        c.font = H
        c.fill = PatternFill("solid", fgColor=INK)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BOX
    ws.row_dimensions[row].height = 30
    if widths:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w


wb = Workbook()

# ================================================================ 1. quote sheet
ws = wb.active
ws.title = "Per-site pricing"
sheet_head(ws, "Per-site pricing — AIDTECH Liberia",
           "14 Monrovia businesses. Prices in USD, tiered by what each site actually contains.")

COLS = ["Business", "Tier", "Go-live", "Content day", "Care / mo", "GBP setup",
        "One-off total", "12-mo total", "What they're buying"]
header_row(ws, 4, COLS, [26, 8, 11, 12, 12, 11, 13, 13, 46])

r = 5
for name, slug, tier, go, cd, care, gbp, what, why in SITES:
    one_off = go + cd + gbp
    year = one_off + care * 12
    vals = [name, tier, go, cd, care, gbp, one_off, year, what]
    for i, v in enumerate(vals, 1):
        c = ws.cell(row=r, column=i, value=v)
        c.font = BODY
        c.border = BOX
        if i in (3, 4, 5, 6, 7, 8):
            c.number_format = '"$"#,##0'
            c.alignment = Alignment(horizontal="right")
        elif i == 2:
            c.alignment = Alignment(horizontal="center")
        else:
            c.alignment = Alignment(vertical="top", wrap_text=True)
        if i == 7:
            c.font = MONEY
    ws.row_dimensions[r].height = 30
    if r % 2 == 0:
        for i in range(1, 10):
            ws.cell(row=r, column=i).fill = PatternFill("solid", fgColor=GREY)
    r += 1

# totals row
ws.cell(row=r, column=1, value="14 sites").font = BOLD
ws.cell(row=r, column=7, value=f"=SUM(G5:G{r-1})").number_format = '"$"#,##0'
ws.cell(row=r, column=7).font = Font(bold=True, size=11, color=ACCENT)
ws.cell(row=r, column=8, value=f"=SUM(H5:H{r-1})").number_format = '"$"#,##0'
ws.cell(row=r, column=8).font = Font(bold=True, size=11, color=ACCENT)
ws.cell(row=r, column=9, value="If all 14 closed at list, before any discount").font = SUB
for i in range(1, 10):
    ws.cell(row=r, column=i).fill = PatternFill("solid", fgColor=GREEN)
    ws.cell(row=r, column=i).border = BOX

ws.freeze_panes = "A5"
ws.auto_filter.ref = f"A4:I{r-1}"

# ================================================================ 2. tiers
ws2 = wb.create_sheet("Tiers & add-ons")
sheet_head(ws2, "Tiers and add-ons", "Quote the tier, then add what the business actually needs.")

header_row(ws2, 4, ["Tier", "Range", "What's included"], [30, 18, 78])
r = 5
for k in (1, 2, 3):
    label, rng, desc = TIERS[k]
    ws2.cell(row=r, column=1, value=label).font = BOLD
    ws2.cell(row=r, column=2, value=rng).font = MONEY
    ws2.cell(row=r, column=3, value=desc).font = BODY
    ws2.cell(row=r, column=3).alignment = Alignment(wrap_text=True, vertical="top")
    ws2.row_dimensions[r].height = 34
    for i in range(1, 4):
        ws2.cell(row=r, column=i).border = BOX
    r += 1

r += 1
ws2.cell(row=r, column=1, value="Add-ons").font = H_TITLE
r += 1
header_row(ws2, r, ["Item", "Price", "Notes"], [30, 18, 78])
r += 1
for item, price, note in ADDONS:
    ws2.cell(row=r, column=1, value=item).font = BOLD
    ws2.cell(row=r, column=2, value=price).font = MONEY
    ws2.cell(row=r, column=3, value=note).font = BODY
    ws2.cell(row=r, column=3).alignment = Alignment(wrap_text=True, vertical="top")
    ws2.row_dimensions[r].height = 30
    for i in range(1, 4):
        ws2.cell(row=r, column=i).border = BOX
    r += 1

r += 1
ws2.cell(row=r, column=1, value="Anchors that work").font = H_TITLE
r += 1
ANCHORS = [
    ("\"$250 and it's live this week with your real menu and photos\"",
     "Best-converting line. Use for Tier 1. Bundles go-live + content day, drops the GBP line."),
    ("\"Most clients land between $200 and $500 depending on what you need it to do\"",
     "Use when they ask 'how much' before you've scoped. Never quote a single number cold."),
    ("\"$150 to get it live, $15 a month to keep it current\"",
     "Splits the decision. The monthly feels trivial next to the one-off."),
]
for a, b in ANCHORS:
    ws2.cell(row=r, column=1, value=a).font = BODY
    ws2.cell(row=r, column=1).alignment = Alignment(wrap_text=True, vertical="top")
    ws2.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    ws2.row_dimensions[r].height = 20
    r += 1
    ws2.cell(row=r, column=1, value=b).font = SUB
    ws2.cell(row=r, column=1).alignment = Alignment(wrap_text=True, vertical="top")
    ws2.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    ws2.row_dimensions[r].height = 20
    r += 2

# ================================================================ 3. rationale
ws3 = wb.create_sheet("Why each price")
sheet_head(ws3, "Why each business is priced where it is",
           "Grounded in what's actually built — section count, images, cart, forms.")

header_row(ws3, 4, ["Business", "Tier", "Go-live", "Rationale"], [26, 8, 11, 90])
r = 5
for name, slug, tier, go, cd, care, gbp, what, why in SITES:
    ws3.cell(row=r, column=1, value=name).font = BOLD
    ws3.cell(row=r, column=2, value=tier).alignment = Alignment(horizontal="center")
    ws3.cell(row=r, column=3, value=go).number_format = '"$"#,##0'
    ws3.cell(row=r, column=3).font = MONEY
    ws3.cell(row=r, column=4, value=why).font = BODY
    ws3.cell(row=r, column=4).alignment = Alignment(wrap_text=True, vertical="top")
    ws3.row_dimensions[r].height = 42
    for i in range(1, 5):
        ws3.cell(row=r, column=i).border = BOX
    if r % 2 == 0:
        for i in range(1, 5):
            ws3.cell(row=r, column=i).fill = PatternFill("solid", fgColor=GREY)
    r += 1

# ================================================================ 4. caveats
ws4 = wb.create_sheet("Guidance")
sheet_head(ws4, "Pricing guidance", "Read before you quote anyone.")

ws4.column_dimensions["A"].width = 120
NOTES = [
    ("What these prices assume", "h"),
    ("Built and working — the demo you're showing is the product. No design phase to fund.", "n"),
    ("Static hosting on Vercel/GitHub Pages is free, so hosting isn't a cost you're passing on at this tier.", "n"),
    ("One revision round included. Further rounds are billed or folded into the care plan.", "n"),
    ("Payment in USD cash or Mobile Money (MTN / Orange). MTN MoMo is the default for small business.", "n"),
    ("", "n"),
    ("What is NOT included", "h"),
    ("Domain registration — roughly $10–12/yr for .com, more via a local .com.lr registrar. Pass through at cost.", "n"),
    ("Professional photography — the content day is phone photos, not a studio shoot.", "n"),
    ("Copywriting in French or any language beyond English.", "n"),
    ("Ongoing SEO beyond the one-time Google Business Profile setup.", "n"),
    ("", "n"),
    ("How to protect the price", "h"),
    ("Never quote a single flat number on the first message. Give a range, then scope.", "n"),
    ("The demo does the negotiating. They've already seen it working — price is the only open question.", "n"),
    ("Anchor high-tier businesses (IPCLL, Tripologic, Shine) at $450–500. They compare you to agencies, not freelancers.", "n"),
    ("For Tier 1, use the $250 bundle. It closes faster than a $150 quote plus add-ons, and you keep the content day.", "n"),
    ("Do not discount the care plan to win the build. It's the only recurring revenue you have.", "n"),
    ("", "n"),
    ("Collection", "h"),
    ("50% up front on anything over $300. Full payment before removing the demo ribbon.", "n"),
    ("The ribbon is your leverage — 'Design demo — prepared for AIDTECH Liberia' comes off when it's paid.", "n"),
    ("Invoice same day. Liberian small business pays faster when the request is immediate.", "n"),
]
r = 4
for text, kind in NOTES:
    c = ws4.cell(row=r, column=1, value=text)
    if kind == "h":
        c.font = Font(bold=True, size=11, color=ACCENT)
        ws4.row_dimensions[r].height = 22
    else:
        c.font = BODY
        c.alignment = Alignment(wrap_text=False, vertical="top")
        ws4.row_dimensions[r].height = 17
    r += 1

out = os.path.join(ROOT, "PRICING.xlsx")
wb.save(out)
print("saved:", out)
print("sheets:", wb.sheetnames)
