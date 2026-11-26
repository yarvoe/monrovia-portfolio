# -*- coding: utf-8 -*-
"""Page renderers: 4 restaurant/cafe layouts, 2 hotel variants, 2 beauty, retail,
pharmacy, and corporate."""
import json
from _lib import (ICON, esc, wa_link, nav, fab, footer, lightbox, map_card,
                  rating_strip, menu_items, menu_board, initials)


def gallery_html(b):
    g = b.get("gallery", [])
    if not g:
        return ""
    cells = []
    for i, item in enumerate(g):
        f, variant = item
        cls = "g-item"
        if variant == "wide":
            cls += " g-item--wide"
        if variant == "tall":
            cls += " g-item--tall"
        alt = esc(b["name"] + " photo " + str(i + 1))
        cells.append(f'<div class="{cls}" data-lightbox="img/{f}" role="img" aria-label="{alt}"><img src="img/{f}" alt="{alt}" loading="lazy"></div>')
    return f"""<div class="gallery reveal">{''.join(cells)}</div>"""


def gallery_section(b, title="Inside the place", eyebrow="Gallery", sub=None):
    if not b.get("gallery"):
        return ""
    sub_html = f'<p class="lede">{esc(sub)}</p>' if sub else ""
    return f"""<section class="section section--tint" id="gallery">
  <div class="wrap">
    <div class="section-head reveal">
      <div><span class="eyebrow">{eyebrow}</span><h2 class="h2" style="margin-top:.8rem">{title}</h2>{sub_html}</div>
    </div>
    {gallery_html(b)}
  </div>
</section>"""


def features_html(b):
    out = []
    for i, (ic, t, d) in enumerate(b.get("features", [])):
        out.append(f'<div class="feature reveal" data-d="{i % 4}"><div class="ic">{ICON.get(ic, ICON["star"])}</div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>')
    return f'<div class="grid grid-4">{ "".join(out) }</div>'


def hours_table(b, hours):
    rows = ""
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    for i, d in enumerate(days):
        rows += f'<tr data-day="{i+1 if i<6 else 0}"><td>{d}</td><td>{esc(hours.get(d, "—"))}</td></tr>'
    return f'<table class="hours-table">{rows}</table>'


def reviews_html(quotes):
    out = []
    for i, (q, name, role) in enumerate(quotes):
        out.append(f"""<div class="quote-card reveal" data-d="{i%3}">
  <span class="q-mark">“</span>
  <p>{esc(q)}</p>
  <div class="q-who"><span class="q-av">{esc(initials(name))}</span><div><b>{esc(name)}</b><span>{esc(role)}</span></div></div>
</div>""")
    return f'<div class="grid grid-3">{"".join(out)}</div>'


# ============================== RESTAURANTS ==============================
def render_restaurant(b, layout="latin"):
    """layout: latin (Oporto), liberian (Authentic), terracotta, cafe (Kaldis)"""
    nav_links = [(l, h) for l, h in b["nav"]]
    parts = [nav(b, nav_links, cta_label=b["wa_cta"])]

    # ---------- HERO ----------
    if layout == "cafe":
        parts.append(f"""<main id="top">
<section class="hero hero--split">
  <div class="wrap hero-split-grid">
    <div class="hero-copy reveal">
      <span class="eyebrow">{esc(b['hero_eyebrow'])}</span>
      <h1 class="display">{b['hero_h1']}</h1>
      <p class="lede">{esc(b['hero_sub'])}</p>
      <div class="btn-row hero-ctas">
        <a class="btn" href="#menu">{ICON['coffee']} See the menu</a>
        <a class="btn btn--ghost" href="{wa_link(b['wa'], b['wa_msg'])}" target="_blank" rel="noopener">{ICON['wa']} Pre-order on WhatsApp</a>
      </div>
      <div class="stats">{''.join(f'<div class="stat"><b>{esc(v)}</b><span>{esc(l)}</span></div>' for v, l in b['stats'])}</div>
    </div>
    <div class="hero-media reveal" data-d="2">
      <div class="frame"><img src="img/hero.webp" alt="{esc(b['name'])} interior" fetchpriority="high"></div>
      <div class="hero-float"><span class="ic">{ICON['clock']}</span><div><b>Bakes out at 7am</b><span>Get there before the croissants go</span></div></div>
    </div>
  </div>
</section>""")
    elif layout == "latin":
        parts.append(f"""<main id="top">
<section class="hero hero--bleed">
  <div class="bg"><img src="img/hero.webp" alt="{esc(b['name'])} grilled plate" fetchpriority="high"></div>
  <div class="wrap inner">
    <div class="reveal">
      <span class="eyebrow">{esc(b['hero_eyebrow'])}</span>
      <h1 class="display">{b['hero_h1']}</h1>
      <p class="lede">{esc(b['hero_sub'])}</p>
      <div class="btn-row hero-ctas">
        <a class="btn" href="#menu">{ICON['arrow']} View the menu</a>
        <a class="btn btn--ghost" href="{wa_link(b['wa'], b['wa_msg'])}" target="_blank" rel="noopener">{ICON['wa']} Book a table</a>
      </div>
    </div>
  </div>
</section>
<section class="section--tight"><div class="wrap">
  <div class="rating-strip reveal">
    <div class="rating-chip"><span class="stars">★★★★★</span><b>140+ reviews</b><span>· from Sinkor regulars</span></div>
    <div class="rating-chip"><b>Open 7 days</b><span>· kitchen until late</span></div>
    <div class="rating-chip"><b>Groups &amp; private hire</b><span>· call ahead</span></div>
  </div>
</div></section>""")
    elif layout == "liberian":
        parts.append(f"""<main id="top">
<section class="hero hero--split" style="background:linear-gradient(180deg,var(--paper) 0%,var(--tint) 100%)">
  <div class="wrap hero-split-grid">
    <div class="hero-copy reveal">
      <span class="eyebrow">{esc(b['hero_eyebrow'])}</span>
      <h1 class="display">{b['hero_h1']}</h1>
      <p class="lede">{esc(b['hero_sub'])}</p>
      <div class="btn-row hero-ctas">
        <a class="btn" href="{wa_link(b['wa'], b['wa_msg'])}" target="_blank" rel="noopener">{ICON['wa']} Order on WhatsApp</a>
        <a class="btn btn--ghost" href="#catering">Catering &amp; events {ICON['arrow']}</a>
      </div>
      <div class="stats">{''.join(f'<div class="stat"><b>{esc(v)}</b><span>{esc(l)}</span></div>' for v, l in b['stats'])}</div>
    </div>
    <div class="hero-media reveal" data-d="2">
      <div class="frame" style="aspect-ratio:4/4.2"><img src="img/hero.webp" alt="Signature dish at {esc(b['name'])}" fetchpriority="high"></div>
      <div class="hero-float"><span class="ic">{ICON['leaf']}</span><div><b>Market-fresh daily</b><span>Greens &amp; fish bought each morning</span></div></div>
    </div>
  </div>
</section>""")
    else:  # terracotta
        parts.append(f"""<main id="top">
<section class="hero hero--split">
  <div class="wrap hero-split-grid">
    <div class="hero-copy reveal">
      <span class="eyebrow">{esc(b['hero_eyebrow'])}</span>
      <h1 class="display">{b['hero_h1']}</h1>
      <p class="lede">{esc(b['hero_sub'])}</p>
      <div class="btn-row hero-ctas">
        <a class="btn" href="#menu">{ICON['arrow']} Today's specials</a>
        <a class="btn btn--ghost" href="{wa_link(b['wa'], b['wa_msg'])}" target="_blank" rel="noopener">{ICON['wa']} Reserve a table</a>
      </div>
      <div class="stats">{''.join(f'<div class="stat"><b>{esc(v)}</b><span>{esc(l)}</span></div>' for v, l in b['stats'])}</div>
    </div>
    <div class="hero-media reveal" data-d="2">
      <div class="frame"><img src="img/hero.webp" alt="{esc(b['name'])}" fetchpriority="high"></div>
      <div class="hero-float"><span class="ic">{ICON['calendar']}</span><div><b>Reserve the long table</b><span>Groups of 6+ on WhatsApp</span></div></div>
    </div>
  </div>
</section>""")

    # ---------- MENU ----------
    parts.append(f"""<section class="section" id="menu">
  <div class="wrap">
    <div class="section-head reveal">
      <div><span class="eyebrow">The menu</span><h2 class="h2" style="margin-top:.8rem">{"What we're serving" if layout!="cafe" else "Coffee, bakes & plates"}</h2>
      <p class="lede">Sample prices shown in USD — the local standard. Tap any item's name or message us; WhatsApp has the last word on today's availability.</p></div>
    </div>
    <div class="reveal">{menu_board(b['panels'], "Kaldi's Koffee" if layout=="cafe" else b['name'], "MONROVIA · LIBERIA", panel_scope="menu")}</div>
    <div class="menu-note reveal">Prices are indicative and shown in USD. Ask about Lonestar &amp; Orange Money — both accepted.</div>
  </div>
</section>""")

    # ---------- FEATURES / STORY ----------
    if layout == "cafe":
        parts.append(f"""<section class="section section--tint" id="story">
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">Why Kaldi's</span><h2 class="h2" style="margin-top:.8rem">A coffee shop that takes coffee seriously</h2></div></div>
    {features_html(b)}
  </div>
</section>""")
    elif layout == "latin":
        parts.append(f"""<section class="section" id="events">
  <div class="wrap split">
    <div class="split-media reveal"><img src="img/g2.webp" alt="Inside {esc(b['name'])}" loading="lazy"></div>
    <div class="split-copy reveal" data-d="1">
      <span class="eyebrow">Lounge &amp; events</span>
      <h2 class="h2">Friday is a whole different restaurant</h2>
      <p class="lede">After 8pm the grill keeps going but the lounge takes over — DJ, big screens for football, and the kind of crowd that orders one more round.</p>
      <ul class="checklist">
        <li><span class="ck">{ICON['check']}</span><span>DJ nights every Friday &amp; Saturday</span></li>
        <li><span class="ck">{ICON['check']}</span><span>Live football on the big screen</span></li>
        <li><span class="ck">{ICON['check']}</span><span>Private hire for birthdays &amp; office parties</span></li>
        <li><span class="ck">{ICON['check']}</span><span>Full bar until late</span></li>
      </ul>
      <div class="btn-row"><a class="btn" href="{wa_link(b['wa'], 'Hello Oporto Grill! I would like to enquire about booking the lounge for an event.')}" target="_blank" rel="noopener">{ICON['wa']} Enquire about events</a></div>
    </div>
  </div>
</section>""")
    elif layout == "liberian":
        parts.append(f"""<section class="section section--tint" id="catering">
  <div class="wrap split">
    <div class="split-copy reveal">
      <span class="eyebrow">Catering &amp; events</span>
      <h2 class="h2">We cater the occasions that matter</h2>
      <p class="lede">Weddings, naming ceremonies, religious events and office lunches — cooked in real pots, served hot, for 10 to 200 guests.</p>
      <div class="checklist">
        {''.join(f'<li><span class="ck">{ICON["check"]}</span><span><b>{esc(s["name"])}</b> — {esc(s["desc"])}</span></li>' for s in b['services_list'])}
      </div>
      <a class="btn" href="{wa_link(b['wa'], 'Hello Authentic Taste! I would like a catering quote. Event type and guest count: ')}" target="_blank" rel="noopener">{ICON['wa']} Get a catering quote</a>
    </div>
    <div class="split-media reveal" data-d="1"><img src="img/g2.webp" alt="Guests dining at {esc(b['name'])}" loading="lazy"></div>
  </div>
</section>""")
    else:
        parts.append(f"""<section class="section section--tint" id="reserve">
  <div class="wrap split">
    <div class="split-media reveal"><img src="img/g1.webp" alt="{esc(b['name'])} bar" loading="lazy"></div>
    <div class="split-copy reveal" data-d="1">
      <span class="eyebrow">Reservations</span>
      <h2 class="h2">Hold the table. Skip the wait.</h2>
      <p class="lede">Weekday lunch fills fast, and Friday after-work fills faster. Send the details and your table is held.</p>
      <div class="steps" style="margin-top:1.4rem">
        <div class="step"><span class="s-num">1</span><div><b>Message us</b><p>Date, time and how many seats.</p></div></div>
        <div class="step"><span class="s-num">2</span><div><b>We hold it</b><p>Confirmed on WhatsApp — 30-minute grace period.</p></div></div>
        <div class="step"><span class="s-num">3</span><div><b>Order the special</b><p>The chalkboard is right by the door.</p></div></div>
      </div>
      <div class="btn-row"><a class="btn" href="{wa_link(b['wa'], 'Hello Terracotta! I would like to reserve a table. Date, time and number of guests: ')}" target="_blank" rel="noopener">{ICON['wa']} Reserve a table</a></div>
    </div>
  </div>
</section>""")

    # ---------- GALLERY ----------
    parts.append(gallery_section(b, "Inside " + b["name"]))

    # ---------- VISIT ----------
    parts.append(visit_section(b))

    # ---------- CTA ----------
    parts.append(cta_band(b, b["wa_cta"]))
    parts.append("</main>")
    parts.append(footer(b, extra_cols=[("Hours", ["Mon–Sat · see below", "Sunday · check WhatsApp"])]))
    parts.append(fab(b))
    parts.append(lightbox())
    return "\n".join(p for p in parts if p)


def visit_section(b):
    return f"""<section class="section" id="visit">
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">Visit us</span><h2 class="h2" style="margin-top:.8rem">Find {esc(b['name'])}</h2></div></div>
    <div class="visit-grid">
      <div class="visit-info reveal">
        <div class="info-row"><span class="ic">{ICON['pin']}</span><div><b>{esc(b['street'])}</b><span>{esc(b['area'])}, Liberia</span></div></div>
        <div class="info-row"><span class="ic">{ICON['phone']}</span><div><b>Call or WhatsApp</b><a href="tel:{b['phone_tel']}">{esc(b['phone'])}</a></div></div>
        <div class="info-row"><span class="ic">{ICON['clock']}</span><div><b>Opening hours</b><span>{esc(b.get('hours_short',''))}</span></div></div>
        <p class="small" style="max-width:40ch">{esc(b.get('visit_note',''))}</p>
        <div class="btn-row" style="margin-top:.4rem">
          <a class="btn" href="{wa_link(b['wa'], b['wa_msg'])}" target="_blank" rel="noopener">{ICON['wa']} Message on WhatsApp</a>
          <a class="btn btn--ghost" href="https://maps.google.com/?q={b['map_query'].replace(' ','+')}" target="_blank" rel="noopener">{ICON['pin']} Directions</a>
        </div>
      </div>
      <div class="reveal" data-d="1">{map_card(b)}</div>
    </div>
  </div>
</section>"""


def cta_band(b, label):
    return f"""<section class="section--tight">
  <div class="wrap">
    <div class="cta-band reveal">
      <div class="cta-grid">
        <div>
          <h2 class="display">Ready when you are.</h2>
          <p class="lede">One message gets it done — {esc(b['wa_cta'].lower())}, questions, or a quick booking. We reply fast.</p>
        </div>
        <div class="btn-row">
          <a class="btn btn--light" href="{wa_link(b['wa'], b['wa_msg'])}" target="_blank" rel="noopener">{ICON['wa']} {esc(label)}</a>
          <a class="btn btn--ghost" style="color:var(--paper);border-color:rgba(255,255,255,.35)" href="tel:{b['phone_tel']}">{ICON['phone']} Call us</a>
        </div>
      </div>
    </div>
  </div>
</section>"""
