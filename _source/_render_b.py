# -*- coding: utf-8 -*-
"""Renderers: hotels, beauty, retail, pharmacy, corporate."""
import json
from _lib import (ICON, esc, wa_link, nav, fab, footer, lightbox, map_card,
                  rating_strip, initials, AIDTECH_URL)
from _render_a import gallery_section, features_html, cta_band, visit_section, reviews_html


def booking_form(b, mode="room"):
    """WhatsApp-powered booking/enquiry form. No backend needed — opens wa.me."""
    if mode == "room":
        fields = f"""
<div class="form-grid">
  <div class="field"><label for="bf-name">Full name</label><input id="bf-name" name="name" data-label="Name" required placeholder="Your name"></div>
  <div class="field"><label for="bf-phone">Phone / WhatsApp</label><input id="bf-phone" name="phone" data-label="Phone" required placeholder="+231 ..." inputmode="tel"></div>
  <div class="field"><label for="bf-in">Check-in</label><input id="bf-in" name="checkin" data-label="Check-in" type="date" required></div>
  <div class="field"><label for="bf-out">Check-out</label><input id="bf-out" name="checkout" data-label="Check-out" type="date" required></div>
  <div class="field"><label for="bf-room">Room type</label><select id="bf-room" name="room" data-label="Room">
    {''.join(f'<option>{esc(r["name"])}</option>' for r in b.get("rooms", []))}
    <option>Not sure yet — advise me</option>
  </select></div>
  <div class="field"><label for="bf-guests">Guests</label><select id="bf-guests" name="guests" data-label="Guests">
    <option>1 adult</option><option>2 adults</option><option>2 adults + 1 child</option><option>3+ / family</option>
  </select></div>
  <div class="field field--full"><label for="bf-notes">Anything else? (airport shuttle, late arrival)</label><textarea id="bf-notes" name="notes" data-label="Notes" placeholder="e.g. arriving on the SN Brussels flight, need RIA pick-up"></textarea></div>
</div>"""
        intro = f"Hello {b['name']}! I'd like to book a room:"
    else:
        fields = f"""
<div class="form-grid">
  <div class="field"><label for="bf-name">Full name</label><input id="bf-name" name="name" data-label="Name" required placeholder="Your name"></div>
  <div class="field"><label for="bf-phone">Phone / WhatsApp</label><input id="bf-phone" name="phone" data-label="Phone" required placeholder="+231 ..." inputmode="tel"></div>
  <div class="field"><label for="bf-date">Preferred date</label><input id="bf-date" name="date" data-label="Date" type="date" required></div>
  <div class="field"><label for="bf-time">Preferred time</label><input id="bf-time" name="time" data-label="Time" type="time" required></div>
  <div class="field field--full"><label for="bf-service">Service</label><select id="bf-service" name="service" data-label="Service">
    {''.join(f'<option>{esc(p["name"])}</option>' for g in b.get("services", []) for p in g["items"]) if b.get("services") else ''}
    <option>Not sure — recommend something</option>
  </select></div>
  <div class="field field--full"><label for="bf-notes">Notes</label><textarea id="bf-notes" name="notes" data-label="Notes" placeholder="Anything we should know?"></textarea></div>
</div>"""
        intro = f"Hello {b['name']}! I'd like to book an appointment:"
    return f"""<form class="form-card reveal" data-wa-form data-wa="{b['wa']}" data-wa-intro="{esc(intro)}" id="book-form">
  <h3 class="h3" style="margin-bottom:1.2rem">{"Request your stay" if mode=="room" else "Request your appointment"}</h3>
  {fields}
  <button class="btn" type="submit" style="width:100%">{ICON['wa']} Send on WhatsApp</button>
  <p class="form-note">{ICON['shield']}<span>{esc(b.get('booking_note',''))}</span></p>
  <div class="form-success">Request prepared — WhatsApp is opening with your details filled in. If it didn't open, message us directly on {esc(b['phone'])}.</div>
</form>"""


def rooms_section(b):
    cards = []
    for r in b.get("rooms", []):
        cards.append(f"""<div class="room-card reveal">
  <div class="room-media"><img src="img/{r['img']}" alt="{esc(r['name'])} at {esc(b['name'])}" loading="lazy"></div>
  <div class="room-body">
    <div class="card-meta"><span class="badge">{esc(r['name'])}</span></div>
    <h3 class="h3" style="margin-top:.3rem">{esc(r['name'])}</h3>
    <p class="small">{esc(r['desc'])}</p>
    <div class="room-amen">{''.join(f'<span>{esc(a)}</span>' for a in r['amen'])}</div>
    <div class="room-foot">
      <div class="room-price">{esc(r['price'])} <small>/ {esc(r['unit'])}</small></div>
      <a class="btn btn--sm" href="{wa_link(b['wa'], 'Hello '+b['name']+'! I would like to book the '+r['name']+'. Dates: ')}" target="_blank" rel="noopener">{ICON['wa']} Reserve</a>
    </div>
  </div>
</div>""")
    return f"""<section class="section" id="rooms">
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">Rooms &amp; rates</span><h2 class="h2" style="margin-top:.8rem">Pick your room. Book it direct.</h2>
    <p class="lede">Rates are indicative and include Wi-Fi and utilities. Book direct and there's no platform commission — and no email tag.</p></div></div>
    <div class="grid" style="gap:1.1rem">{''.join(cards)}</div>
  </div>
</section>"""


def amenities_html(b):
    return f"""<section class="section--tight section--tint">
  <div class="wrap">
    <div class="amenities reveal">
      {''.join(f'<div class="amenity">{ICON["check"]} {esc(a)}</div>' for a in b.get("amenities", []))}
    </div>
  </div>
</section>"""


# ============================== HOTELS ==============================
def render_hotel(b, variant="lodge"):
    parts = [nav(b, b["nav"], cta_label=b["wa_cta"])]
    sub = esc(b['hero_sub'])
    if variant == "lodge":
        parts.append(f"""<main id="top">
<section class="hero hero--bleed" style="min-height:clamp(520px,80vh,720px)">
  <div class="bg"><img src="img/hero.webp" alt="{esc(b['name'])} exterior" fetchpriority="high"></div>
  <div class="wrap inner">
    <div class="reveal">
      <span class="eyebrow">{esc(b['hero_eyebrow'])}</span>
      <h1 class="display">{b['hero_h1']}</h1>
      <p class="lede" style="max-width:52ch">{sub}</p>
      <div class="btn-row hero-ctas">
        <a class="btn btn--light" href="#booking">{ICON['calendar']} Check availability</a>
        <a class="btn btn--ghost" href="#rooms">{ICON['arrow']} View rooms &amp; rates</a>
      </div>
    </div>
  </div>
</section>
<section class="section--tight"><div class="wrap">
  <div class="stats" style="justify-content:center;gap:2rem 3.6rem">
    {''.join(f'<div class="stat" style="text-align:center"><b>{esc(v)}</b><span>{esc(l)}</span></div>' for v, l in b['stats'])}
  </div>
</div></section>""")
    else:
        parts.append(f"""<main id="top">
<section class="hero hero--split" style="padding-top:clamp(2rem,4vw,3rem)">
  <div class="wrap hero-split-grid">
    <div class="hero-copy reveal">
      <span class="eyebrow">{esc(b['hero_eyebrow'])}</span>
      <h1 class="display">{b['hero_h1']}</h1>
      <p class="lede">{sub}</p>
      <div class="btn-row hero-ctas">
        <a class="btn" href="#booking">{ICON['calendar']} Book direct</a>
        <a class="btn btn--ghost" href="#rooms">{ICON['arrow']} Rooms &amp; rates</a>
      </div>
      <div class="stats">{''.join(f'<div class="stat"><b>{esc(v)}</b><span>{esc(l)}</span></div>' for v, l in b['stats'])}</div>
    </div>
    <div class="hero-media reveal" data-d="2">
      <div class="frame" style="aspect-ratio:4/4.3"><img src="img/hero.webp" alt="{esc(b['name'])}" fetchpriority="high"></div>
      <div class="hero-float"><span class="ic">{ICON['car']}</span><div><b>Airport shuttle, 24/7</b><span>Roberts International transfers</span></div></div>
    </div>
  </div>
</section>""")

    parts.append(f"""<section class="section--tight"><div class="wrap">
  {f'<div class="rating-strip reveal"><div class="rating-chip"><span class="stars">★★★★½</span><b>{b["rating"]}</b><span>· {b.get("reviews","")} Google reviews</span></div><div class="rating-chip"><b>Direct booking</b><span>· no platform commission</span></div><div class="rating-chip"><b>Reply fast</b><span>· usually within an hour</span></div></div>' if b.get('rating') else ''}
  <div style="margin-top:1.6rem"><div class="section-head reveal" style="margin-bottom:1.2rem"><div><span class="eyebrow">Why book direct</span></div></div>{features_html(b)}</div>
</div></section>""")

    parts.append(rooms_section(b))
    parts.append(amenities_html(b))

    if variant == "diana":
        parts.append(f"""<section class="section" id="dining">
  <div class="wrap split">
    <div class="split-media reveal"><img src="img/g2.webp" alt="{esc(b['name'])} restaurant" loading="lazy"></div>
    <div class="split-copy reveal" data-d="1">
      <span class="eyebrow">Restaurant &amp; bar</span>
      <h2 class="h2">Dinner downstairs, no taxi required</h2>
      <p class="lede">{esc(b.get('restaurant_note',''))}</p>
      <ul class="checklist">
        <li><span class="ck">{ICON['check']}</span><span>Breakfast, lunch and dinner served daily</span></li>
        <li><span class="ck">{ICON['check']}</span><span>Room service for hotel guests</span></li>
        <li><span class="ck">{ICON['check']}</span><span>Conference room with catering for up to 40</span></li>
      </ul>
      <a class="btn btn--ghost" href="{wa_link(b['wa'], 'Hello Diana Hotel! I would like to ask about the restaurant / conference room.')}" target="_blank" rel="noopener">{ICON['wa']} Ask about dining &amp; events</a>
    </div>
  </div>
</section>""")

    parts.append(gallery_section(b, "A look around"))
    parts.append(f"""<section class="section" id="booking">
  <div class="wrap">
    <div class="split" style="align-items:start">
      <div class="reveal">
        <span class="eyebrow">Booking</span>
        <h2 class="h2" style="margin:.8rem 0 1rem">Book in two minutes</h2>
        <p class="lede">{esc(b.get('booking_note',''))}</p>
        <div class="steps" style="margin-top:1.6rem">
          <div class="step"><span class="s-num">1</span><div><b>Send your dates</b><p>Room type and guest count — the form does the rest.</p></div></div>
          <div class="step"><span class="s-num">2</span><div><b>Get confirmation</b><p>Availability and total on WhatsApp, no hold fees.</p></div></div>
          <div class="step"><span class="s-num">3</span><div><b>Pay on arrival</b><p>Cash, card, Lonestar or Orange Money.</p></div></div>
        </div>
      </div>
      {booking_form(b, mode="room")}
    </div>
  </div>
</section>""")
    parts.append(visit_section(b))
    parts.append(cta_band(b, b["wa_cta"]))
    parts.append("</main>")
    parts.append(footer(b, extra_cols=[("Reception", ["Open 24 hours", "Airport shuttle desk"])]))
    parts.append(fab(b))
    parts.append(lightbox())
    return "\n".join(p for p in parts if p)


# ============================== BEAUTY ==============================
def services_html(b):
    groups = []
    for g in b.get("services", []):
        rows = "".join(
            f"""<div class="svc"><div><div class="svc-name">{esc(i['name'])}</div><div class="svc-desc">{esc(i['desc'])}</div></div><span class="svc-dur">{esc(i['dur'])}</span><span class="svc-price">{esc(i['price'])}</span></div>"""
            for i in g["items"])
        groups.append(f'<div class="reveal" style="margin-bottom:2rem"><h3 class="h3" style="margin-bottom:.4rem">{esc(g["group"])}</h3><div class="svc-list">{rows}</div></div>')
    return f"""<section class="section" id="services">
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">Price list</span><h2 class="h2" style="margin-top:.8rem">Every service, every price</h2>
    <p class="lede">No surprises at the till. Prices in USD; Lonestar and Orange Money accepted.</p></div></div>
    <div class="grid grid-2" style="gap:1rem 3rem">{''.join(groups)}</div>
  </div>
</section>"""


def style_enquiry(b):
    return f"""<form class="form-card reveal" data-wa-form data-wa="{b['wa']}" data-wa-intro="Hello {b['name']}! I'd like help choosing / ordering from your boutique:">
  <h3 class="h3" style="margin-bottom:1.2rem">Ask a stylist</h3>
  <div class="form-grid">
    <div class="field"><label for="u-name">Your name</label><input id="u-name" name="name" data-label="Name" required placeholder="Your name"></div>
    <div class="field"><label for="u-phone">Phone / WhatsApp</label><input id="u-phone" name="phone" data-label="Phone" required placeholder="+231 ..." inputmode="tel"></div>
    <div class="field field--full"><label for="u-look">What are you looking for?</label><select id="u-look" name="looking" data-label="Looking for">
      <option>Fragrance — help me choose</option><option>A watch</option><option>Sunglasses</option><option>A bag</option><option>A gift</option><option>Something else</option>
    </select></div>
    <div class="field field--full"><label for="u-notes">Tell us more</label><textarea id="u-notes" name="notes" data-label="Notes" placeholder="e.g. a fresh everyday scent under $50, or a gift for my sister"></textarea></div>
  </div>
  <button class="btn" type="submit" style="width:100%">{ICON['wa']} Send to a stylist</button>
  <p class="form-note">{ICON['shield']}<span>We reply with options, prices and delivery — usually within the hour.</span></p>
  <div class="form-success">Message ready — WhatsApp is opening with your details. If it didn't open, call {esc(b['phone'])}.</div>
</form>"""


def render_beauty(b, variant="glow"):
    parts = [nav(b, b["nav"], cta_label=b["wa_cta"], cart=bool(b.get("products")))]
    parts.append(f"""<main id="top">
<section class="hero hero--split" style="background:linear-gradient(160deg,var(--paper) 30%,var(--tint) 100%)">
  <div class="wrap hero-split-grid">
    <div class="hero-copy reveal">
      <span class="eyebrow">{esc(b['hero_eyebrow'])}</span>
      <h1 class="display">{b['hero_h1']}</h1>
      <p class="lede">{esc(b['hero_sub'])}</p>
      <div class="btn-row hero-ctas">
        <a class="btn" href="{wa_link(b['wa'], b['wa_msg'])}" target="_blank" rel="noopener">{ICON['wa']} {esc(b['wa_cta'])}</a>
        <a class="btn btn--ghost" href="#{"services" if b.get("services") else "shop"}">{("See our services" if variant=="glow" else ("Salon services" if b.get("services") else "Shop the lookbook"))} {ICON['arrow']}</a>
      </div>
      <div class="stats">{''.join(f'<div class="stat"><b>{esc(v)}</b><span>{esc(l)}</span></div>' for v, l in b['stats'])}</div>
    </div>
    <div class="hero-media reveal" data-d="2">
      <div class="frame" style="aspect-ratio:4/4.4"><img src="img/hero.webp" alt="{esc(b['name'])} interior" fetchpriority="high"></div>
      <div class="hero-float"><span class="ic">{ICON['sparkle']}</span><div><b>{esc(b.get('hours_short','Open today'))}</b><span>Walk-ins welcome, bookings preferred</span></div></div>
    </div>
  </div>
</section>""")

    parts.append(f'<section class="section--tight"><div class="wrap">{features_html(b)}</div></section>')

    if variant == "mas":
        # shop first for the concept store angle
        cards = []
        for p in b["products"]:
            tag = f'<span class="badge p-tag">{esc(p["tag"])}</span>' if p.get("tag") else ""
            cards.append(f"""<div class="p-card reveal">
  <div class="p-media"><img src="img/{p['img']}" alt="{esc(p['name'])}" loading="lazy">{tag}</div>
  <div class="p-body">
    <span class="p-cat">{esc(p['cat'])}</span>
    <h4>{esc(p['name'])}</h4>
    <span class="tiny" style="line-height:1.45">{esc(p['desc'])}</span>
    <div class="p-price">${p['price']:.2f} <small>USD</small></div>
    <button class="p-add" data-add="{p['id']}">{ICON['plus']} Add to basket</button>
  </div>
</div>""")
        parts.append(f"""<section class="section section--tint" id="shop">
  <div class="wrap">
    <div class="section-head reveal">
      <div><span class="eyebrow">The shop</span><h2 class="h2" style="margin-top:.8rem">K-beauty &amp; salon favourites</h2>
      <p class="lede">In-stock skincare and hair products. Add to your basket, then check out on WhatsApp — delivery across Monrovia.</p></div>
    </div>
    <div class="grid grid-4">{''.join(cards)}</div>
  </div>
</section>""")
    elif variant == "upstyle":
        cards = []
        for p in b["products"]:
            tag = f'<span class="badge p-tag">{esc(p["tag"])}</span>' if p.get("tag") else ""
            cards.append(f"""<div class="p-card reveal">
  <div class="p-media"><img src="img/{p['img']}" alt="{esc(p['name'])}" loading="lazy">{tag}</div>
  <div class="p-body">
    <span class="p-cat">{esc(p['cat'])}</span>
    <h4>{esc(p['name'])}</h4>
    <span class="tiny" style="line-height:1.45">{esc(p['desc'])}</span>
    <div class="p-price">${p['price']:.2f} <small>USD</small></div>
    <button class="p-add" data-add="{p['id']}">{ICON['plus']} Add to basket</button>
  </div>
</div>""")
        parts.append(f"""<section class="section section--tint" id="shop">
  <div class="wrap">
    <div class="section-head reveal">
      <div><span class="eyebrow">Lookbook</span><h2 class="h2" style="margin-top:.8rem">The shelf this week</h2>
      <p class="lede">Photographed in store. Add to your basket and finish on WhatsApp — we confirm stock and send a payment request.</p></div>
    </div>
    <div class="grid grid-4">{''.join(cards)}</div>
    <div class="order-banner reveal" style="margin-top:1.8rem">
      <span class="ob-ic">{ICON['shield']}</span>
      <div><b>Checkout in your chat, not a stranger's cart</b><span>Lonestar &amp; Orange Money · same-day delivery in Monrovia · receipt on WhatsApp</span></div>
    </div>
  </div>
</section>""")

    if variant == "upstyle":
        parts.append(f"""<section class="section" id="fragrance">
  <div class="wrap split">
    <div class="split-copy reveal">
      <span class="eyebrow">Fragrance, properly</span>
      <h2 class="h2">Find the one people remember</h2>
      <p class="lede">Every fragrance on our shelf is stocked because someone here wears it. Tell us what you like — warm, fresh, floral — and we'll send three options to try in store.</p>
      <div class="checklist">
        <li><span class="ck">{ICON['check']}</span><span>Authentic stock only — verified supply</span></li>
        <li><span class="ck">{ICON['check']}</span><span>Test in store before you buy</span></li>
        <li><span class="ck">{ICON['check']}</span><span>Gift wrap with a handwritten note, free</span></li>
        <li><span class="ck">{ICON['check']}</span><span>Bottles over $40 come with two 2ml samples</span></li>
      </div>
      <a class="btn" href="{wa_link(b['wa'], 'Hello UpStyle! Could you send me three fragrance options? I like: ')}" target="_blank" rel="noopener">{ICON['wa']} Ask for recommendations</a>
    </div>
    <div class="split-media reveal" data-d="1"><img src="img/g2.webp" alt="Fragrance display" loading="lazy"></div>
  </div>
</section>""")

    parts.append(gallery_section(b, "A look inside"))
    if b.get("services"):
        parts.append(services_html(b))

    parts.append(f"""<section class="section {'section--tint' if variant=='glow' else ''}" id="book">
  <div class="wrap">
    <div class="split" style="align-items:start">
      <div class="reveal">
        <span class="eyebrow">{"Personal shopping" if variant=="upstyle" else "Appointments"}</span>
        <h2 class="h2" style="margin:.8rem 0 1rem">{'Book your time' if b.get('services') else 'Not sure what to pick?'}</h2>
        <p class="lede">{"Choose the service and the time that works — we'll confirm on WhatsApp and hold the slot." if variant=="glow" else ("Pick a treatment or send your basket, and we'll confirm on WhatsApp." if b.get("services") else "Tell us what you're after and a stylist will reply with options, prices and delivery.")}</p>
        <div class="steps" style="margin-top:1.6rem">
          <div class="step"><span class="s-num">1</span><div><b>Send the request</b><p>Service, date and time — 30 seconds.</p></div></div>
          <div class="step"><span class="s-num">2</span><div><b>We confirm</b><p>Your slot is held; no deposit needed.</p></div></div>
          <div class="step"><span class="s-num">3</span><div><b>Arrive &amp; relax</b><p>Come 5 minutes early, leave glowing.</p></div></div>
        </div>
      </div>
      {booking_form(b, mode="service") if b.get("services") else style_enquiry(b)}
    </div>
  </div>
</section>""")
    parts.append(visit_section(b))
    parts.append(cta_band(b, b["wa_cta"]))
    parts.append("</main>")
    parts.append(footer(b, extra_cols=[("Hours", [esc(b.get("hours_short","")), "Sunday — by appointment"])]))
    parts.append(fab(b))
    parts.append(lightbox())
    # cart drawer + overlay for shop variants
    if b.get("products"):
        parts.append("""<div class="cart-overlay"></div>
<aside class="cart-drawer" aria-label="Your basket">
  <div class="cart-head"><h3>Your basket</h3><button class="btn btn--ghost btn--sm" data-cart-close aria-label="Close">✕</button></div>
  <div class="cart-items"></div>
  <div class="cart-foot">
    <div class="cart-total"><span>Total</span><b>$0.00</b></div>
    <a class="btn" id="cart-wa" href="#" target="_blank" rel="noopener">""" + ICON['wa'] + """ Checkout on WhatsApp</a>
    <div class="pay-chips" style="justify-content:center"><span class="pay-chip"><i class="y"></i>Lonestar Money</span><span class="pay-chip"><i class="o"></i>Orange Money</span><span class="pay-chip">Cash</span></div>
    <p class="small">We'll confirm stock &amp; delivery before any payment.</p>
  </div>
</aside>""")
    return "\n".join(p for p in parts if p)


# ============================== SPA ==============================
def render_spa(b):
    parts = [nav(b, b["nav"], cta_label=b["wa_cta"])]
    parts.append(f"""<main id="top">
<section class="hero hero--bleed" style="min-height:clamp(540px,82vh,740px)">
  <div class="bg"><img src="img/hero.webp" alt="{esc(b['name'])} at Colony Club" fetchpriority="high"></div>
  <div class="wrap inner">
    <div class="reveal">
      <span class="eyebrow">{esc(b['hero_eyebrow'])}</span>
      <h1 class="display">{b['hero_h1']}</h1>
      <p class="lede" style="max-width:50ch">{esc(b['hero_sub'])}</p>
      <div class="btn-row hero-ctas">
        <a class="btn btn--light" href="#packages">{ICON['sparkle']} View packages</a>
        <a class="btn btn--ghost" href="{wa_link(b['wa'], b['wa_msg'])}" target="_blank" rel="noopener">{ICON['wa']} Book a treatment</a>
      </div>
    </div>
  </div>
</section>
<section class="section--tight"><div class="wrap">
  <div class="stats" style="justify-content:center;gap:2rem 3.6rem">
    {''.join(f'<div class="stat" style="text-align:center"><b>{esc(v)}</b><span>{esc(l)}</span></div>' for v, l in b['stats'])}
  </div>
</div></section>""")
    parts.append(f'<section class="section--tight"><div class="wrap">{features_html(b)}</div></section>')

    # packages
    pk = []
    for p in b.get("packages", []):
        tag = f'<span class="badge">{esc(p["tag"])}</span>' if p.get("tag") else ""
        pk.append(f"""<div class="card reveal">
  <div class="card-body">
    {tag}
    <h3 class="h3" style="margin-top:.4rem">{esc(p['name'])}</h3>
    <p class="small">{esc(p['desc'])}</p>
    <div class="card-price">{esc(p['price'])} <small>per person</small></div>
  </div>
  <div class="card-foot"><a class="btn btn--sm" style="width:100%" href="{wa_link(b['wa'], 'Hello Pamper Palace Spa! I would like to book the '+p['name']+' package. Preferred date: ')}" target="_blank" rel="noopener">{ICON['wa']} Book this package</a></div>
</div>""")
    parts.append(f"""<section class="section section--tint" id="packages">
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">Packages</span><h2 class="h2" style="margin-top:.8rem">Make an afternoon of it</h2>
    <p class="lede">Treatments packaged together — the way a spa day is meant to work.</p></div></div>
    <div class="grid grid-4">{''.join(pk)}</div>
  </div>
</section>""")
    parts.append(services_html(b))
    parts.append(gallery_section(b, "The setting"))
    parts.append(f"""<section class="section section--tint" id="book">
  <div class="wrap">
    <div class="split" style="align-items:start">
      <div class="reveal">
        <span class="eyebrow">Reserve</span>
        <h2 class="h2" style="margin:.8rem 0 1rem">Your quiet afternoon is one message away</h2>
        <p class="lede">Tell us the treatment and time. We'll confirm and hold the room — no deposit for regular bookings.</p>
        <div class="steps" style="margin-top:1.6rem">
          <div class="step"><span class="s-num">1</span><div><b>Choose</b><p>A treatment or a package.</p></div></div>
          <div class="step"><span class="s-num">2</span><div><b>Confirm</b><p>We hold your room and send directions to the Colony Club gate.</p></div></div>
          <div class="step"><span class="s-num">3</span><div><b>Unwind</b><p>Arrive 15 minutes early for sauna access.</p></div></div>
        </div>
      </div>
      {booking_form(b, mode="service") if b.get("services") else style_enquiry(b)}
    </div>
  </div>
</section>""")
    parts.append(visit_section(b))
    parts.append(cta_band(b, b["wa_cta"]))
    parts.append("</main>")
    parts.append(footer(b, extra_cols=[("Hours", [esc(b.get("hours_short","")), "Book ahead on weekends"])]))
    parts.append(fab(b))
    parts.append(lightbox())
    return "\n".join(p for p in parts if p)


# ============================== PHARMACY ==============================
def render_pharmacy(b, variant="lucky"):
    parts = [nav(b, b["nav"], cta_label=b["wa_cta"])]
    if variant == "lucky":
        cats = []
        for i, (name, items) in enumerate(b["categories"]):
            lis = "".join(f"<li>{esc(t)}</li>" for t in items)
            cats.append(f'<div class="card reveal" data-d="{i%3}" style="padding:1.3rem 1.4rem"><h3 class="h3" style="font-size:1.02rem;margin-bottom:.7rem">{esc(name)}</h3><ul class="checklist" style="margin:0;gap:.45rem">{lis.replace("<li>","<li style=\'font-size:.82rem;display:flex;gap:.55rem;align-items:flex-start\'>"+"<span class=\'ck\'>"+ICON["check"]+"</span>")}</ul></div>')
        parts.append(f"""<main id="top">
<section class="hero hero--split">
  <div class="wrap hero-split-grid">
    <div class="hero-copy reveal">
      <span class="eyebrow">{esc(b['hero_eyebrow'])}</span>
      <h1 class="display">{b['hero_h1']}</h1>
      <p class="lede">{esc(b['hero_sub'])}</p>
      <div class="btn-row hero-ctas">
        <a class="btn" href="{wa_link(b['wa'], b['wa_msg'])}" target="_blank" rel="noopener">{ICON['wa']} Refill on WhatsApp</a>
        <a class="btn btn--ghost" href="tel:{b['phone_tel']}">{ICON['phone']} Call the pharmacy</a>
      </div>
      <div class="stats">{''.join(f'<div class="stat"><b>{esc(v)}</b><span>{esc(l)}</span></div>' for v, l in b['stats'])}</div>
    </div>
    <div class="hero-media reveal" data-d="2">
      <div class="frame" style="aspect-ratio:4/4.2"><img src="img/hero.webp" alt="{esc(b['name'])} pharmacy interior" fetchpriority="high"></div>
      <div class="hero-float"><span class="ic">{ICON['clock']}</span><div><b>Open right now</b><span>24 hours · 7 days · 365 days</span></div></div>
    </div>
  </div>
</section>""")
        parts.append(f'<section class="section--tight"><div class="wrap">{features_html(b)}</div></section>')

        parts.append(f"""<section class="section section--tint" id="order">
  <div class="wrap">
    <div class="split" style="align-items:start">
      <div class="reveal">
        <span class="eyebrow">Refill &amp; order</span>
        <h2 class="h2" style="margin:.8rem 0 1rem">Send the prescription. Skip the queue.</h2>
        <p class="lede">Snap a photo of your prescription or type your list. We'll confirm availability, brand and total — then have it ready, or bring it to you.</p>
        <div class="order-banner" style="margin-top:1.4rem">
          <span class="ob-ic">{ICON['truck']}</span>
          <div><b>Delivery around Sinkor &amp; central Monrovia</b><span>Priced by distance · pay on delivery or by Mobile Money</span></div>
        </div>
        <div class="pay-chips" style="margin-top:1rem"><span class="pay-chip"><i class="y"></i>Lonestar Money</span><span class="pay-chip"><i class="o"></i>Orange Money</span><span class="pay-chip">Cash on delivery</span></div>
        <p class="tiny" style="margin-top:1.2rem;max-width:46ch">Note: prescription-only medicines are dispensed only against a valid prescription, in line with Pharmacy Board of Liberia rules.</p>
      </div>
      <form class="form-card reveal" data-wa-form data-wa="{b['wa']}" data-wa-intro="Hello Lucky Pharmacy! I would like to order / refill:">
        <h3 class="h3" style="margin-bottom:1.2rem">Request a refill or order</h3>
        <div class="field"><label for="p-name">Your name</label><input id="p-name" name="name" data-label="Name" required placeholder="Your name"></div>
        <div class="field"><label for="p-phone">Phone / WhatsApp</label><input id="p-phone" name="phone" data-label="Phone" required placeholder="+231 ..." inputmode="tel"></div>
        <div class="field"><label for="p-items">Medicines needed</label><textarea id="p-items" name="items" data-label="Items" required placeholder="e.g. Coartem 20/120 x1, Paracetamol 500mg x2 packs"></textarea></div>
        <div class="field"><label for="p-fulfil">Pickup or delivery</label><select id="p-fulfil" name="fulfil" data-label="Fulfilment"><option>Pick up in store</option><option>Deliver to me</option></select></div>
        <div class="field"><label for="p-addr">Address (if delivery)</label><input id="p-addr" name="address" data-label="Address" placeholder="Area / landmark"></div>
        <button class="btn" type="submit" style="width:100%">{ICON['wa']} Send request on WhatsApp</button>
        <p class="form-note">{ICON['shield']}<span>Attach a photo of your prescription in the WhatsApp chat — it speeds things up.</span></p>
        <div class="form-success">Request ready — WhatsApp is opening with your details. If it didn't open, call {esc(b['phone'])}.</div>
      </form>
    </div>
  </div>
</section>""")

        parts.append(f"""<section class="section" id="wholesale">
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">What we stock</span><h2 class="h2" style="margin-top:.8rem">Retail shelves, wholesale volumes</h2>
    <p class="lede">A sample of the categories in stock — message us for the full availability list and trade pricing.</p></div></div>
    <div class="grid grid-3">{''.join(cats)}</div>
    <div class="btn-row reveal" style="margin-top:1.6rem"><a class="btn" href="{wa_link(b['wa'], 'Hello Lucky Pharmacy! Please send me the wholesale availability list and trade pricing.')}" target="_blank" rel="noopener">{ICON['wa']} Request wholesale pricing</a></div>
  </div>
</section>""")
        parts.append(gallery_section(b, "Inside the pharmacy"))
        # branches
        brs = "".join(f"""<div class="card reveal"><div class="card-body">
  <div class="card-meta">{'<span class="badge">Main branch</span>' if br.get('main') else ''}<span>Open 24 hours</span></div>
  <h3 class="h3" style="font-size:1.1rem">{esc(br['name'])}</h3>
  <p class="small">{esc(br['addr'])}</p>
  <p class="small">{esc(br['hours'])}</p>
  <div class="btn-row" style="margin-top:.6rem"><a class="text-link" href="tel:{br['phone'].replace(' ','')}">{ICON['phone']} {esc(br['phone'])}</a></div>
</div></div>""" for br in b["branches"])
        parts.append(f"""<section class="section section--tint" id="branches">
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">Branches</span><h2 class="h2" style="margin-top:.8rem">Where to find us</h2></div></div>
    <div class="grid grid-3">{brs}</div>
    <p class="tiny reveal" style="margin-top:1.2rem">Adding more branches? This section is built to list them automatically.</p>
  </div>
</section>""")
        parts.append(visit_section(b))
        parts.append(cta_band(b, b["wa_cta"]))
    else:  # shine — wholesale first
        caps = "".join(f'<div class="split" style="padding:1.2rem 0;border-bottom:1px solid var(--line)"><div><b style="font-size:1rem">{esc(t)}</b><p class="small" style="margin-top:.3rem">{esc(d)}</p></div></div>' for t, d in b["capabilities"])
        parts.append(f"""<main id="top">
<section class="hero hero--split">
  <div class="wrap hero-split-grid">
    <div class="hero-copy reveal">
      <span class="eyebrow">{esc(b['hero_eyebrow'])}</span>
      <h1 class="display">{b['hero_h1']}</h1>
      <p class="lede">{esc(b['hero_sub'])}</p>
      <div class="btn-row hero-ctas">
        <a class="btn" href="#trade">{ICON['mail']} Request a quote</a>
        <a class="btn btn--ghost" href="{wa_link(b['wa'], b['wa_msg'])}" target="_blank" rel="noopener">{ICON['wa']} Talk to us</a>
      </div>
      <div class="stats">{''.join(f'<div class="stat"><b>{esc(v)}</b><span>{esc(l)}</span></div>' for v, l in b['stats'])}</div>
    </div>
    <div class="hero-media reveal" data-d="2">
      <div class="frame" style="aspect-ratio:4/4.2"><img src="img/hero.webp" alt="{esc(b['name'])} distribution facility" fetchpriority="high"></div>
      <div class="hero-float"><span class="ic">{ICON['shield']}</span><div><b>Licensed wholesaler</b><span>Pharmacy Board of Liberia</span></div></div>
    </div>
  </div>
</section>
<section class="section--tight"><div class="wrap">{features_html(b)}</div></section>
<section class="section" id="capabilities">
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">Capabilities</span><h2 class="h2" style="margin-top:.8rem">What we supply, and how</h2></div></div>
    <div class="split" style="align-items:start">
      <div style="min-width:0">{caps}</div>
      <div class="split-media reveal" style="aspect-ratio:4/4.4"><img src="img/hero.webp" alt="Warehouse operations" loading="lazy"></div>
    </div>
  </div>
</section>
<section class="section section--tint" id="sectors">
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">Who we supply</span><h2 class="h2" style="margin-top:.8rem">Trusted across sectors</h2></div></div>
    <div class="pill-row reveal" style="gap:.7rem">{''.join(f'<span class="pill" style="font-size:.86rem;padding:.6rem 1rem">{esc(s)}</span>' for s in b['sectors'])}</div>
  </div>
</section>
<section class="section" id="trade">
  <div class="wrap">
    <div class="split" style="align-items:start">
      <div class="reveal">
        <span class="eyebrow">Open an account</span>
        <h2 class="h2" style="margin:.8rem 0 1rem">Trade pricing, formal quotations</h2>
        <p class="lede">Send us your requirement list and institution details. We return a formal quotation with lead times and documentation suitable for your finance and procurement teams.</p>
        <div class="accred" style="margin-top:1.4rem"><span>Registered wholesaler</span><span>Consignment notes</span><span>Pro-forma invoices</span><span>Cold-chain log</span></div>
        <p class="tiny" style="margin-top:1.4rem;max-width:46ch">Medicines are dispensed in line with Pharmacy Board of Liberia regulations. Documentation available for audit on request.</p>
      </div>
      <form class="form-card reveal" data-wa-form data-wa="{b['wa']}" data-wa-intro="Hello Shine Pharmaceuticals! New trade enquiry from your website:">
        <h3 class="h3" style="margin-bottom:1.2rem">Request a quotation</h3>
        <div class="form-grid">
          <div class="field"><label for="s-org">Organisation</label><input id="s-org" name="org" data-label="Organisation" required placeholder="Clinic / NGO name"></div>
          <div class="field"><label for="s-name">Contact person</label><input id="s-name" name="name" data-label="Contact" required placeholder="Full name"></div>
          <div class="field"><label for="s-email">Email</label><input id="s-email" name="email" data-label="Email" type="email" placeholder="procurement@example.org"></div>
          <div class="field"><label for="s-phone">Phone / WhatsApp</label><input id="s-phone" name="phone" data-label="Phone" required placeholder="+231 ..." inputmode="tel"></div>
          <div class="field field--full"><label for="s-req">Requirement</label><textarea id="s-req" name="requirement" data-label="Requirement" required placeholder="e.g. 200 doses of Coartem, 500 packs of paracetamol, delivery to Gbarnga"></textarea></div>
          <div class="field field--full"><label for="s-when">Needed by</label><input id="s-when" name="deadline" data-label="Needed by" type="date"></div>
        </div>
        <button class="btn" type="submit" style="width:100%">{ICON['wa']} Send enquiry on WhatsApp</button>
        <div class="form-success">Enquiry ready — WhatsApp is opening with your details. If it didn't open, call {esc(b['phone'])}.</div>
      </form>
    </div>
  </div>
</section>""")
        parts.append(visit_section(b))
        parts.append(cta_band(b, b["wa_cta"]))
    parts.append("</main>")
    parts.append(footer(b, extra_cols=[("Hours", [esc(b.get("hours_short","")), "24-hour line where applicable"])]))
    parts.append(fab(b))
    parts.append(lightbox())
    return "\n".join(p for p in parts if p)


# ============================== CORPORATE ==============================
def render_corporate(b, variant="mining"):
    parts = [nav(b, b["nav"], cta_label=b["wa_cta"])]
    parts.append(f"""<main id="top">
<section class="hero hero--bleed" style="min-height:clamp(540px,84vh,720px)">
  <div class="bg"><img src="img/hero.webp" alt="{esc(b['name'])} operations" fetchpriority="high"></div>
  <div class="wrap inner">
    <div class="reveal">
      <span class="eyebrow">{esc(b['hero_eyebrow'])}</span>
      <h1 class="display">{b['hero_h1']}</h1>
      <p class="lede" style="max-width:54ch">{esc(b['hero_sub'])}</p>
      <div class="btn-row hero-ctas">
        <a class="btn" href="{wa_link(b['wa'], b['wa_msg'])}" target="_blank" rel="noopener">{ICON['wa']} {esc(b['wa_cta'])}</a>
        <a class="btn btn--ghost" href="#{"operations" if variant=="mining" else "projects"}">{ICON['arrow']} See our work</a>
      </div>
    </div>
  </div>
</section>
<section class="section--tight"><div class="wrap">
  <div class="stat-band reveal">
    {''.join(f'<div class="stat-cell"><b>{esc(v)}</b><span>{esc(l)}</span></div>' for v, l in b['stats'])}
  </div>
</div></section>""")
    parts.append(f'<section class="section--tight"><div class="wrap">{features_html(b)}</div></section>')

    if variant == "mining":
        ops = "".join(f"""<div class="case-card reveal">
  <div class="case-body">
    <div class="case-meta">{''.join(f'<span>{esc(m)}</span>' for m in op['meta'])}</div>
    <h4 style="margin-top:.6rem">{esc(op['name'])}</h4>
    <p>{esc(op['desc'])}</p>
    <div style="margin-top:.8rem"><span class="badge">{esc(op['tag'])}</span></div>
  </div>
</div>""" for op in b["operations"])
        comp = "".join(f'<div class="step"><span class="s-num">{str(i+1).zfill(2)}</span><div><b>{esc(t)}</b><p>{esc(d)}</p></div></div>' for i, (t, d) in enumerate(b["compliance"]))
        parts.append(f"""<section class="section" id="operations">
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">Operations</span><h2 class="h2" style="margin-top:.8rem">Two counties, active sites</h2>
    <p class="lede">Licensed alluvial and dredge operations, run by resident teams with monthly production reporting.</p></div></div>
    <div class="grid grid-2">{ops}</div>
  </div>
</section>
<section class="section section--tint" id="compliance">
  <div class="wrap split">
    <div class="split-copy reveal">
      <span class="eyebrow">Compliance</span>
      <h2 class="h2">Paperwork that stands up</h2>
      <p class="lede">Due diligence is the first conversation any serious partner has. We keep ours ready.</p>
      <div class="steps" style="margin-top:1.6rem">{comp}</div>
      <a class="btn btn--ghost" href="{wa_link(b['wa'], 'Hello Tripologic Mining! Please share the documentation pack (under NDA) for review.')}" target="_blank" rel="noopener">{ICON['mail']} Request the documentation pack</a>
    </div>
    <div class="split-media reveal" data-d="1"><img src="img/g1.webp" alt="Dredge operation" loading="lazy"></div>
  </div>
</section>
<section class="section" id="investors">
  <div class="wrap">
    <div class="split" style="align-items:start">
      <div class="reveal">
        <span class="eyebrow">Investors &amp; partners</span>
        <h2 class="h2" style="margin:.8rem 0 1rem">What we share, under NDA</h2>
        <table class="spec-table">
          <tr><td>Licences &amp; permits</td><td>On request (NDA)</td></tr>
          <tr><td>Operating areas</td><td>River Cess · Grand Gedeh</td></tr>
          <tr><td>Production history</td><td>Monthly records available</td></tr>
          <tr><td>Site visits</td><td>By arrangement</td></tr>
          <tr><td>Structure</td><td>Liberian-registered company</td></tr>
        </table>
      </div>
      <form class="form-card reveal" data-wa-form data-wa="{b['wa']}" data-wa-intro="Hello Tripologic Mining! New investor / partnership enquiry:">
        <h3 class="h3" style="margin-bottom:1.2rem">Start a conversation</h3>
        <div class="field"><label for="t-name">Your name</label><input id="t-name" name="name" data-label="Name" required placeholder="Full name"></div>
        <div class="field"><label for="t-org">Company / fund</label><input id="t-org" name="org" data-label="Organisation" placeholder="Organisation"></div>
        <div class="field"><label for="t-email">Email</label><input id="t-email" name="email" data-label="Email" type="email" placeholder="you@company.com"></div>
        <div class="field"><label for="t-int">Interest</label><select id="t-int" name="interest" data-label="Interest"><option>Investment / JV</option><option>Offtake agreement</option><option>Equipment partnership</option><option>Documentation review</option><option>Other</option></select></div>
        <div class="field"><label for="t-msg">Message</label><textarea id="t-msg" name="message" data-label="Message" placeholder="Tell us about your interest"></textarea></div>
        <button class="btn" type="submit" style="width:100%">{ICON['wa']} Send enquiry on WhatsApp</button>
        <div class="form-success">Enquiry ready — WhatsApp is opening with your details. If it did not open, call {esc(b['phone'])}.</div>
      </form>
    </div>
  </div>
</section>""")
    else:  # IPCLL
        proj = "".join(f"""<div class="case-card reveal">
  <div class="case-media"><img src="img/{['g1.webp','g2.webp','g3.webp'][i%3]}" alt="{esc(p['name'])}" loading="lazy"></div>
  <div class="case-body">
    <div class="case-meta">{''.join(f'<span>{esc(m)}</span>' for m in p['meta'])}<span>{esc(p['tag'])}</span></div>
    <h4 style="margin-top:.6rem">{esc(p['name'])}</h4>
    <p>{esc(p['desc'])}</p>
  </div>
</div>""" for i, p in enumerate(b["projects"]))
        caps = "".join(f'<div class="step"><span class="s-num">{str(i+1).zfill(2)}</span><div><b>{esc(t)}</b><p>{esc(d)}</p></div></div>' for i, (t, d) in enumerate(b["capabilities"]))
        parts.append(f"""<section class="section" id="capabilities">
  <div class="wrap split">
    <div class="split-copy reveal">
      <span class="eyebrow">Capabilities</span>
      <h2 class="h2">What we actually do on site</h2>
      <p class="lede">Survey-led, engineer-supervised works — with the procurement muscle to keep materials on site.</p>
      <div class="steps" style="margin-top:1.6rem">{caps}</div>
    </div>
    <div class="split-media reveal" data-d="1"><img src="img/g1.webp" alt="Surveying works" loading="lazy"></div>
  </div>
</section>
<section class="section section--tint" id="projects">
  <div class="wrap">
    <div class="section-head reveal"><div><span class="eyebrow">Selected projects</span><h2 class="h2" style="margin-top:.8rem">Delivered, or under delivery</h2>
    <p class="lede">A snapshot of recent work — full references available in our capability statement.</p></div></div>
    <div class="grid grid-3">{proj}</div>
  </div>
</section>
<section class="section" id="procurement">
  <div class="wrap">
    <div class="split" style="align-items:start">
      <div class="reveal">
        <span class="eyebrow">Procurement</span>
        <h2 class="h2" style="margin:.8rem 0 1rem">Tender-ready, field-tested</h2>
        <p class="lede">{esc(b.get('procurement_note',''))}</p>
        <table class="spec-table" style="margin-top:1.4rem">
          <tr><td>Registration</td><td>Incorporated in Liberia</td></tr>
          <tr><td>Ownership</td><td>100% Liberian-owned</td></tr>
          <tr><td>Statement</td><td>Capability statement on request</td></tr>
          <tr><td>Bid support</td><td>BOQ pricing &amp; method statements</td></tr>
        </table>
        <div class="pill-row" style="margin-top:1.2rem">{''.join(f'<span class="pill">{esc(s)}</span>' for s in b['sectors'])}</div>
      </div>
      <form class="form-card reveal" data-wa-form data-wa="{b['wa']}" data-wa-intro="Hello IPCLL! New project / procurement enquiry:">
        <h3 class="h3" style="margin-bottom:1.2rem">Send a project brief</h3>
        <div class="field"><label for="i-org">Organisation</label><input id="i-org" name="org" data-label="Organisation" required placeholder="Company / institution"></div>
        <div class="field"><label for="i-name">Contact person</label><input id="i-name" name="name" data-label="Contact" required placeholder="Full name"></div>
        <div class="field"><label for="i-email">Email</label><input id="i-email" name="email" data-label="Email" type="email" placeholder="procurement@example.org"></div>
        <div class="field"><label for="i-type">Enquiry type</label><select id="i-type" name="type" data-label="Type"><option>Construction works</option><option>Surveying &amp; setting-out</option><option>Procurement / supply</option><option>Tender participation</option><option>Other</option></select></div>
        <div class="field"><label for="i-msg">Project brief</label><textarea id="i-msg" name="message" data-label="Brief" required placeholder="Scope, location and timeline"></textarea></div>
        <button class="btn" type="submit" style="width:100%">{ICON['wa']} Send brief on WhatsApp</button>
        <div class="form-success">Brief ready — WhatsApp is opening with your details. If it did not open, call {esc(b['phone'])}.</div>
      </form>
    </div>
  </div>
</section>""")

    parts.append(gallery_section(b, "From the field"))
    parts.append(visit_section(b))
    parts.append(cta_band(b, b["wa_cta"]))
    parts.append("</main>")
    parts.append(footer(b, extra_cols=[("Company", ["Registered in Liberia", "Compliance & HSE", "Careers"])]))
    parts.append(fab(b))
    parts.append(lightbox())
    return "\n".join(p for p in parts if p)
