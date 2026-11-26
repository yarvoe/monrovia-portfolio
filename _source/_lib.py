# -*- coding: utf-8 -*-
"""AIDTECH Liberia — static site build engine."""
import html, json, os, shutil

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
AIDTECH_URL = "https://aidtech.42web.io/"

FONTS = {
    "playfair": "family=Playfair+Display:wght@500;600;700&family=Inter:wght@400;500;600;700",
    "oswald": "family=Oswald:wght@500;600&family=Inter:wght@400;500;600;700",
    "cormorant": "family=Cormorant+Garamond:wght@500;600;700&family=Karla:wght@400;500;600;700",
    "fraunces": "family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&family=Work+Sans:wght@400;500;600;700",
    "lora": "family=Lora:wght@500;600;700&family=Inter:wght@400;500;600;700",
    "marcellus": "family=Marcellus&family=Mulish:wght@400;500;600;700",
    "italiana": "family=Italiana&family=Jost:wght@400;500;600;700",
    "sora": "family=Sora:wght@400;500;600;700&family=Inter:wght@400;500;600",
    "jost": "family=Cormorant+Garamond:wght@500;600&family=Jost:wght@400;500;600;700",
    "bodoni": "family=Bodoni+Moda:opsz,wght@6..96,500;6..96,600;6..96,700&family=Manrope:wght@400;500;600;700",
    "jakarta": "family=Plus+Jakarta+Sans:wght@400;500;600;700;800",
    "archivo": "family=Archivo:wght@400;500;600;700;800&family=Inter:wght@400;500;600",
    "grotesk": "family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600",
    "barlow": "family=Barlow+Condensed:wght@500;600;700&family=Inter:wght@400;500;600;700",
}

FONT_STACK = {
    "playfair": "'Playfair Display',Georgia,serif",
    "oswald": "'Oswald','Arial Narrow',Impact,sans-serif",
    "cormorant": "'Cormorant Garamond',Georgia,serif",
    "fraunces": "'Fraunces',Georgia,serif",
    "lora": "'Lora',Georgia,serif",
    "marcellus": "'Marcellus',Georgia,serif",
    "italiana": "'Italiana',Georgia,serif",
    "sora": "'Sora',system-ui,sans-serif",
    "jost": "'Cormorant Garamond',Georgia,serif",
    "bodoni": "'Bodoni Moda',Didot,Georgia,serif",
    "jakarta": "'Plus Jakarta Sans',system-ui,sans-serif",
    "archivo": "'Archivo',system-ui,sans-serif",
    "grotesk": "'Space Grotesk',system-ui,sans-serif",
    "barlow": "'Barlow Condensed','Arial Narrow',sans-serif",
}
BODY_STACK = {
    "playfair": "'Inter',system-ui,sans-serif",
    "oswald": "'Inter',system-ui,sans-serif",
    "cormorant": "'Karla',system-ui,sans-serif",
    "fraunces": "'Work Sans',system-ui,sans-serif",
    "lora": "'Inter',system-ui,sans-serif",
    "marcellus": "'Mulish',system-ui,sans-serif",
    "italiana": "'Jost',system-ui,sans-serif",
    "sora": "'Inter',system-ui,sans-serif",
    "jost": "'Jost',system-ui,sans-serif",
    "bodoni": "'Manrope',system-ui,sans-serif",
    "jakarta": "'Plus Jakarta Sans',system-ui,sans-serif",
    "archivo": "'Inter',system-ui,sans-serif",
    "grotesk": "'Inter',system-ui,sans-serif",
    "barlow": "'Inter',system-ui,sans-serif",
}

ICON = {
    "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2 22l5.25-1.38a9.9 9.9 0 0 0 4.79 1.22h.01c5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2Zm0 18.15h-.01a8.2 8.2 0 0 1-4.19-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.2 8.2 0 0 1-1.26-4.38c0-4.54 3.7-8.24 8.25-8.24 2.2 0 4.27.86 5.83 2.42a8.2 8.2 0 0 1 2.41 5.83c0 4.54-3.7 8.23-8.24 8.23Zm4.52-6.16c-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.13-.16.24-.64.8-.78.97-.14.16-.29.18-.54.06-.25-.12-1.05-.39-1.99-1.23-.74-.66-1.23-1.47-1.38-1.72-.14-.25-.02-.38.11-.51.11-.11.25-.29.37-.43.12-.14.16-.25.25-.41.08-.17.04-.31-.02-.43-.06-.12-.56-1.34-.76-1.84-.2-.48-.4-.42-.56-.43h-.48c-.17 0-.43.06-.66.31-.22.25-.86.85-.86 2.07 0 1.22.89 2.4 1.01 2.56.12.17 1.75 2.67 4.23 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.67-1.18.21-.58.21-1.07.15-1.18-.06-.1-.22-.16-.47-.28Z"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 3"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.8 19.8 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.12 4.18 2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.9.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92Z"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "star": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="m12 2 3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2Z"/></svg>',
    "plus": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>',
    "bag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 7h12l1 14H5L6 7Z"/><path d="M9 10V6a3 3 0 0 1 6 0v4"/></svg>',
    "truck": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M1 3h15v13H1z"/><path d="M16 8h4l3 3v5h-7V8Z"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z"/><path d="m9 12 2 2 4-4"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>',
    "calendar": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>',
    "sparkle": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M18.4 5.6l-2.8 2.8M8.4 15.6l-2.8 2.8"/></svg>',
    "leaf": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 20A7 7 0 0 1 4 13c0-5 5-9 16-9 0 11-4 16-9 16Z"/><path d="M4 21c3-7 8-12 14-14"/></svg>',
    "wifi": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M2 8.8a16 16 0 0 1 20 0M5 12.5a11 11 0 0 1 14 0M8.5 16a6 6 0 0 1 7 0"/><circle cx="12" cy="19.5" r="1" fill="currentColor"/></svg>',
    "moon": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8Z"/></svg>',
    "coffee": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M17 8h1a4 4 0 1 1 0 8h-1"/><path d="M3 8h14v9a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4V8Z"/><path d="M6 2v2M10 2v2M14 2v2"/></svg>',
    "link": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>',
    "car": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 17h2l-2-6-3-1-2-3H9L7 10l-3 1-2 6h2"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/></svg>',
}

def esc(s):
    return html.escape(s, quote=True)

def wa_link(number, text):
    from urllib.parse import quote
    return "https://wa.me/%s?text=%s" % (number, quote(text))

def initials(name):
    parts = [p for p in name.replace("&", "").replace("'", "").split() if p]
    return "".join(p[0] for p in parts[:2]).upper()

def head(b, css_extra=""):
    t = b["theme"]
    fonts = FONTS[b["font"]]
    og = b.get("og", b["img"] + "/hero.webp")
    fav = (
        "data:image/svg+xml,"
        + "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='"
        + t["accent"].replace("#", "%23")
        + "'/%3E%3Ctext x='32' y='42' font-family='Georgia,serif' font-size='26' font-weight='700' fill='white' text-anchor='middle'%3E"
        + initials(b["name"])
        + "%3C/text%3E%3C/svg%3E"
    )
    ld = {
        "@context": "https://schema.org",
        "@type": b.get("schema_type", "LocalBusiness"),
        "name": b["name"],
        "description": b["desc"],
        "telephone": b["phone"],
        "address": {
            "@type": "PostalAddress",
            "streetAddress": b["street"],
            "addressLocality": "Monrovia",
            "addressRegion": "Montserrado County",
            "addressCountry": "LR",
        },
        "url": b.get("live_url", ""),
    }
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(b['title'])}</title>
<meta name="description" content="{esc(b['desc'])}">
<meta name="theme-color" content="{t['accent']}">
<meta property="og:title" content="{esc(b['name'])} — {esc(b['tagline'])}">
<meta property="og:description" content="{esc(b['desc'])}">
<meta property="og:type" content="website">
<meta property="og:image" content="{og}">
<link rel="icon" href="{fav}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
<style>.reveal{{opacity:1;transform:none}}</style>
<style id="icon-guard">svg{{width:1em;height:1em;max-width:100%;flex:none}}</style>
<noscript><style>.reveal{{opacity:1!important;transform:none!important}}</style></noscript>
<link rel="stylesheet" href="css/base.css">
{('<style>' + css_extra + '</style>') if css_extra else ''}
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False)}
</script>
</head>
<body style="--f-head:{FONT_STACK[b['font']]};--f-body:{BODY_STACK[b['font']]};--head-w:{b.get('head_w', 600)};--head-ls:{b.get('head_ls', '-0.015em')};--paper:{t['paper']};--paper-2:{t['tint']};--tint:{t['tint']};--card:{t['card']};--ink:{t['ink']};--muted:{t.get('muted', '#6E6A63')};--accent:{t['accent']};--accent-2:{t.get('accent2', t['accent'])};--on-accent:{t.get('on_accent', '#fff')};--line:{t['line']};--line-strong:{t.get('line_strong', t['ink'])};--radius:{b.get('radius', '16px')};--radius-lg:{b.get('radius_lg', '22px')};--shadow-md:0 18px 44px -22px rgba(20,18,14,.28);--shadow-lg:0 30px 70px -34px rgba(20,18,14,.35)">"""

def demo_bar(b):
    return f"""<div class="demo-bar">
  <span class="dot"></span>
  <span><strong>Design demo</strong> — prepared for {esc(b['name'])} by <a href="{AIDTECH_URL}" target="_blank" rel="noopener">AIDTECH Liberia</a>. Sample content, not yet affiliated.<span class="hide-sm"> Contact us to make it official &amp; go live.</span></span>
</div>"""

def nav(b, links, cta_label="Message us", cart=False):
    link_html = "".join(f'<a href="#{h}">{l}</a>' for l, h in links)
    mob = "".join(f'<a href="#{h}">{l}</a>' for l, h in links)
    cart_btn = (
        f'<button class="btn btn--ghost btn--sm cart-toggle" aria-label="Open cart">{ICON["bag"]}<span class="cart-count" style="display:none">0</span></button>'
        if cart else ""
    )
    cta = wa_link(b["wa"], b.get("wa_msg", f"Hello {b['name']}! I found your website and would like to get in touch."))
    return f"""{demo_bar(b)}
<header class="nav">
  <div class="wrap nav-inner">
    <a class="brand" href="#top" aria-label="{esc(b['name'])} home">
      <span class="brand-mark">{initials(b['name'])}</span>
      <span class="brand-name">{esc(b.get('short', b['name']))}<small>{esc(b['kicker'])}</small></span>
    </a>
    <nav class="nav-links" aria-label="Main">{link_html}</nav>
    <div class="nav-actions">
      {cart_btn}
      <a class="btn btn--sm" href="{cta}" target="_blank" rel="noopener">{ICON['wa']}<span class="btn--nav-label">{cta_label}</span></a>
      <button class="burger" aria-label="Menu" aria-expanded="false"><span></span></button>
    </div>
  </div>
</header>
<nav class="mobile-menu" aria-label="Mobile">
  {mob}
  <a class="btn" href="{cta}" target="_blank" rel="noopener">{ICON['wa']} {cta_label}</a>
</nav>"""

def fab(b):
    cta = wa_link(b["wa"], b.get("wa_msg", f"Hello {b['name']}! I found your website and would like to get in touch."))
    return f'<a class="fab" href="{cta}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{ICON["wa"]}<span>WhatsApp</span></a>'

def footer(b, extra_cols=None, note=None):
    yr = "2026"
    cols = extra_cols or []
    extra = ""
    for title, items in cols:
        lis = "".join(f"<li>{i}</li>" for i in items)
        extra += f"<div><h4>{title}</h4><ul>{lis}</ul></div>"
    return f"""<footer class="footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="brand" href="#top">
          <span class="brand-mark">{initials(b['name'])}</span>
          <span class="brand-name">{esc(b.get('short', b['name']))}<small>{esc(b['kicker'])}</small></span>
        </a>
        <p class="f-about">{esc(b['footer_about'])}</p>
      </div>
      <div>
        <h4>Explore</h4>
        <ul>{''.join(f'<li><a href="#{h}">{l}</a></li>' for l, h in b['nav'])}</ul>
      </div>
      {extra}
      <div>
        <h4>Find us</h4>
        <ul>
          <li>{esc(b['street'])},<br>{esc(b['area'])}</li>
          <li><a href="tel:{b['phone_tel']}">{esc(b['phone'])}</a></li>
          <li><a href="{wa_link(b['wa'], 'Hello ' + b['name'] + '!')}" target="_blank" rel="noopener">WhatsApp us directly</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <div>
        <a class="aidtech" href="{AIDTECH_URL}" target="_blank" rel="noopener">
          <span class="a-dot"></span> Developed by <b>AIDTECH Liberia</b>
        </a>
      </div>
      <p class="footer-demo">{note or ('This is a design demonstration prepared by AIDTECH Liberia. It is not affiliated with ' + esc(b['name']) + ' until formally adopted. © ' + yr + ' AIDTECH Liberia.')}</p>
    </div>
  </div>
</footer>
<script src="js/site.js" defer></script>"""

def lightbox():
    # no src until opened — an empty src makes browsers re-request the page URL
    return """<div class="lightbox" role="dialog" aria-label="Image viewer" aria-hidden="true">
  <button class="lb-close" aria-label="Close">&times;</button>
  <img alt="" decoding="async">
</div>"""

def map_card(b):
    from urllib.parse import quote
    q = quote(b["map_query"])
    return f"""<div class="map-card">
  <div class="map-fallback"><b>{esc(b['name'])}</b><span>{esc(b['street'])}<br>{esc(b['area'])}</span></div>
  <iframe src="https://maps.google.com/maps?q={q}&z=15&output=embed" loading="lazy" title="Map to {esc(b['name'])}" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
  <a class="map-cta" href="https://maps.google.com/?q={q}" target="_blank" rel="noopener">{ICON['pin']} Open in Google Maps</a>
</div>"""

def rating_strip(b):
    stars = "★" * int(round(b.get("rating", 5)))
    rv = b.get("reviews")
    rv_txt = f"· {rv}+ Google reviews" if rv else "· Verified local business"
    return f"""<div class="rating-strip reveal">
  <div class="rating-chip"><span class="stars">{stars}</span><b>{b.get('rating', '5.0')}</b><span>{rv_txt}</span></div>
  <div class="rating-chip"><span class="stars">◷</span><b>{esc(b.get('hours_short', 'Open today'))}</b><span>· {esc(b['area_short'])}</span></div>
  <div class="rating-chip"><span class="stars">◎</span><b>WhatsApp orders</b><span>· one-tap from your phone</span></div>
</div>"""

def menu_items(items):
    out = []
    for it in items:
        tag = f'<span class="tag">{it["tag"]}</span>' if it.get("tag") else ""
        price = it.get("price")
        pr = f'<span class="price">{price}</span>' if price else ""
        desc = f'<p>{esc(it.get("desc", ""))}</p>' if it.get("desc") else ""
        out.append(f'<div class="menu-item"><div class="mi-main"><h4>{esc(it["name"])}{tag}</h4>{desc}</div>{pr}</div>')
    return "".join(out)

def menu_board(panels, title, sub, panel_scope="menu", in_board=True):
    tabs = "".join(
        f'<button class="menu-tab{" is-active" if i == 0 else ""}" data-target="{p["id"]}" aria-selected="{"true" if i == 0 else "false"}">{esc(p["label"])}</button>'
        for i, p in enumerate(panels)
    )
    body = "".join(
        f'<div class="menu-panel{" is-active" if i == 0 else ""}" id="{p["id"]}">{menu_items(p["items"])}</div>'
        for i, p in enumerate(panels)
    )
    inner = f"""<div class="menu-tabs" role="tablist" data-scope="#{panel_scope}">{tabs}</div>
<div id="{panel_scope}">{body}</div>"""
    if in_board:
        return f"""<div class="board reveal">
  <div class="board-title">{esc(title)}</div>
  <div class="board-sub">{esc(sub)}</div>
  {inner}
</div>"""
    return inner

def google_fonts_note():
    return ""

def write_site(b, body, css_extra="", js_catalog=None):
    outdir = os.path.join(ROOT, b["folder"])
    os.makedirs(os.path.join(outdir, "css"), exist_ok=True)
    os.makedirs(os.path.join(outdir, "js"), exist_ok=True)
    shutil.copy(os.path.join(SRC, "base.css"), os.path.join(outdir, "css", "base.css"))
    shutil.copy(os.path.join(SRC, "themes.css"), os.path.join(outdir, "css", "themes.css"))
    shutil.copy(os.path.join(SRC, "site.js"), os.path.join(outdir, "js", "site.js"))
    # images
    dst_img = os.path.join(outdir, "img")
    if os.path.isdir(dst_img):
        shutil.rmtree(dst_img)
    shutil.copytree(os.path.join(SRC, "img", b["img"]), dst_img)
    head_html = head(b, css_extra)
    links_css = '<link rel="stylesheet" href="css/themes.css">'
    cat = ""
    if js_catalog:
        cat = '<script>window.CATALOG=' + json.dumps(js_catalog) + ';window.SITE=' + json.dumps({"name": b["name"], "wa": b["wa"]}) + ';</script>'
    else:
        cat = '<script>window.SITE=' + json.dumps({"name": b["name"], "wa": b["wa"]}) + ';</script>'
    full = head_html + links_css + "\n" + cat + "\n" + body
    with open(os.path.join(outdir, "index.html"), "w", encoding="utf-8") as f:
        f.write(full)
    # README
    readme = f"""# {b['name']} — Website MVP

A fast, mobile-first website concept for **{b['name']}** ({b['area']}), built as an outreach demo by [AIDTECH Liberia]({AIDTECH_URL}).

## What's inside
- Responsive one-page site (no frameworks, no build step — pure HTML/CSS/JS)
- One-tap WhatsApp ordering / booking / enquiry flows
- Google Maps embed + structured data (LocalBusiness schema)
- Mobile-first performance: compressed WebP imagery, system-friendly fallbacks

## Run locally
Open `index.html` directly, or serve the folder:

```bash
python3 -m http.server 8080
```

Then visit http://localhost:8080

## Deploy
Any static host works (GitHub Pages, Vercel, Netlify). For Vercel: import the repo and deploy — no build command needed.

## Notes
This is a **design demonstration**. Content, prices and opening hours are samples to be replaced with the business's real information before launch. Imagery is either the business's own public photos (credited to the business) or original concept visuals.

---
Developed by [AIDTECH Liberia]({AIDTECH_URL})
"""
    with open(os.path.join(outdir, "README.md"), "w", encoding="utf-8") as f:
        f.write(readme)
    with open(os.path.join(outdir, "package.json"), "w", encoding="utf-8") as f:
        json.dump({"name": b["slug"], "version": "1.0.0", "private": True, "description": b["name"] + " website concept — AIDTECH Liberia", "scripts": {"start": "python3 -m http.server 8080"}}, f, indent=2)
    with open(os.path.join(outdir, ".nojekyll"), "w") as f:
        f.write("")
    return outdir

def page(b, body, css_extra="", js_catalog=None):
    return write_site(b, body, css_extra, js_catalog)
