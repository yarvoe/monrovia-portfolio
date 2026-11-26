# Monrovia Business Website MVPs — AIDTECH Liberia

**14 fully working, mobile-first websites** built for verified Liberian businesses that don't have one — plus a showcase hub to pitch them from.

Every site is plain HTML + CSS + JS: no frameworks, no build step, no database. They load fast on Lonestar/Orange 4G, take orders and bookings straight to WhatsApp, and can be hosted **free** on GitHub Pages or Vercel.

> **Status:** these are design demonstrations. Menus, prices and opening hours are realistic samples; each site carries a "Design demo — prepared by AIDTECH Liberia" ribbon until the business signs off.

---

## The 14 sites

| # | Business | Sector | Location | The pitch it's built around |
|---|----------|--------|----------|------------------------------|
| 1 | Kaldi's Koffee | Café & Bakery | 15th St, Sinkor | Mobile menu + WhatsApp pre-orders |
| 2 | Oporto Grill | Grill & Lounge | 22nd St, Tubman Blvd | Menu, event bookings, lounge hire |
| 3 | Authentic Taste | Liberian Restaurant | 19th St, Russell Ave | Digital menu + catering inquiries |
| 4 | Terracotta Bar & Restaurant | Bar & Restaurant | Sinkor / Central | Daily specials + reservations |
| 5 | Afrilodge | Hotel | Carey St, Central | Direct booking (zero OTA commission) |
| 6 | Diana Hotel | Hotel & Shuttle | Central Monrovia | Room gallery, rates, reservations |
| 7 | Glow Salon & Spa | Salon & Spa | 13th St, Sinkor | Price list + appointment booking |
| 8 | Màs Beauty & Hair | K-Beauty & Salon | 17th St, Coleman Ave | Skincare shop + salon booking |
| 9 | UpStyle Concept Store | Fragrance & Accessories | Tubman Blvd, Sinkor | Lookbook + MoMo checkout |
| 10 | Pamper Palace Spa | Day Spa | Colony Club, Congo Town | Wellness packages + booking |
| 11 | Lucky Pharmacy | 24-Hour Pharmacy | 22nd St, Tubman Blvd | Branch info, wholesale, refills |
| 12 | Shine Pharmaceuticals | Wholesale Pharmacy | Warren & Benson St | B2B catalog + order portal |
| 13 | Tripologic Mining | Mining | 10th St, Sinkor | Investor profile + compliance docs |
| 14 | Infrastructure & Procurement Liberia (IPCLL) | Engineering & Procurement | 72nd Rd, Paynesville | Project portfolio + tender capability |

All contact numbers are the verified WhatsApp/mobile numbers from the prospect research.

---

## What's in every site

- **Responsive one-page design** — bespoke layout and colour system per sector, not a shared template
- **One-tap WhatsApp** — orders, bookings and enquiry forms all compose a pre-filled `wa.me` message
- **Working interactions** — menu tabs, product basket with quantity control, image lightbox, mobile nav
- **Google Maps embed** + `LocalBusiness` structured data for search visibility
- **Compressed WebP imagery** (~2.4 MB total across all 14 sites)
- **AIDTECH Liberia footer credit** on every page, linking to https://aidtech.42web.io/

### Boutique & pharmacy extras
- **Màs Beauty & Hair** and **UpStyle Concept Store** include a full cart: add items, adjust quantities, and check out to WhatsApp with Lonestar/Orange Money shown as payment options.
- **Lucky Pharmacy** has a refill form with pickup/delivery choice and a branch directory.
- **Shine Pharmaceuticals** and **IPCLL** have formal B2B enquiry forms (requirement lists, tender briefs).

---

## Run it locally

```bash
cd monrovia-sites
python3 -m http.server 8080      # or: npm start
```
Open http://localhost:8080 → redirects to the showcase, or go straight to any site, e.g. `http://localhost:8080/oporto-grill/`.

---

## Go live — start here

See **[GO-LIVE.md](GO-LIVE.md)** for the full runbook. Short version:

```bash
export GH_TOKEN=ghp_xxx  GH_USER=yarvoe  VERCEL_TOKEN=xxx
./GO-LIVE.sh
```

## Publish to GitHub (15 independent repos)

Each site is **already its own git repository** with a committed initial version. To create and push all 15 repos in one go:

1. Create a **classic PAT** with `repo` scope → https://github.com/settings/tokens
2. Run:

```bash
export GH_TOKEN=ghp_your_token_here
export GH_USER=yarvoe
./publish-to-github.sh              # creates repos + pushes
PAGES=1 ./publish-to-github.sh      # also enables GitHub Pages on each
```

Preview first without touching GitHub:

```bash
GH_TOKEN=dummy GH_USER=yarvoe DRY_RUN=1 ./publish-to-github.sh
```

Results are written to `published.txt`, with each repo URL and its `github.io` Pages URL.

**Repos created:** `kaldis-koffee`, `oporto-grill`, `authentic-taste`, `terracotta`, `afrilodge`, `diana-hotel`, `glow-salon-spa`, `mas-beauty-hair`, `upstyle-concept`, `pamper-palace-spa`, `lucky-pharmacy`, `shine-pharmaceuticals`, `tripologic-mining`, `ipcll`, `showcase`.

---

## Publish to Vercel

Every site folder contains a `vercel.json` and needs **no build command** (it's static). Two options:

**A — from the dashboard (fastest)**
Drag any site folder onto https://vercel.com/new. Framework preset: **Other**. Leave build/output commands empty. Deploy. Repeat per site.

**B — from the CLI**

```bash
npm i -g vercel
cd kaldis-koffee && vercel --prod       # first run links the project
# repeat inside each site folder
```

Suggested project names match the repo names, giving URLs like `kaldis-koffee.vercel.app`.

> Note: the Vercel connector available inside this workspace could create projects but not upload file payloads (its API schema passes project settings as a string, while Vercel requires an object). Use option A or B above — both are one command.

---

## Folder layout

```
monrovia-sites/
├── index.html              # redirects to the showcase
├── showcase/               # portfolio hub: all 14 cards + outreach playbook
├── kaldis-koffee/          # each folder = one independent git repo
│   ├── index.html
│   ├── css/base.css        # shared design system
│   ├── css/themes.css      # niche components (menus, rooms, price lists…)
│   ├── js/site.js          # nav, cart, tabs, lightbox, forms
│   ├── img/*.webp          # optimised imagery
│   ├── vercel.json
│   └── README.md
├── oporto-grill/
├── … 12 more sites
├── publish-to-github.sh
└── _source/                # build engine + original content/images (not published)
```

The `_source/` folder holds the Python build engine and full-resolution masters. Edit content there and run `python3 _source/build.py` to regenerate all 14 sites.

---

## Image sourcing — important for your pitch

| Source | Businesses |
|--------|------------|
| **Real photos from the business's public listings** | Kaldi's, Oporto, Authentic Taste, Terracotta, Afrilodge, Diana Hotel, Glow, Pamper Palace (Colony Club grounds), Tripologic |
| **AI-generated concept visuals** | Màs, UpStyle, Lucky Pharmacy, Shine (hero) |
| **Free-license Unsplash photography** | IPCLL, plus two pharmacy detail shots |

Searches for UpStyle, Màs, Lucky Pharmacy and Shine returned **other businesses' photos** (a Delaware salon, a Louisiana spa with the same name, unrelated pharmacies) — those were discarded rather than used. When a business adopts its site, replace concept visuals with real photography; that's also the natural moment to charge for the go-live.

**Before you pitch Tripologic:** they already run a basic WordPress site at tripologicmining.com. Reframe as a rebuild/upgrade, or skip them.

---

## Outreach assets

The showcase hub (`showcase/index.html`) includes:
- a **filterable card per business** with its live demo link
- a **pre-written WhatsApp pitch** on each card, already addressed to that business's number
- a six-step outreach playbook
- honest caveats about the demo ribbon and Tripologic

---

Developed by [AIDTECH Liberia](https://aidtech.42web.io/) · Monrovia, Montserrado County · November 2026
