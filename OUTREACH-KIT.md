# Outreach Kit — 14 Monrovia Prospects

AIDTECH Liberia · November 2026 · companion to the 14 demo websites

---

## Before you contact anyone

| Do | Why |
|---|---|
| Open the demo **on your phone**, on mobile data | Your first credible claim is "this loads fast on MTN/Orange" |
| Screenshot the demo with **their name on it** | The single highest-converting asset you have |
| Check the number is still live on WhatsApp | Numbers change; a dead link kills the pitch |
| Have the go-live price ready | Ranges below — quote confidently, don't negotiate against yourself |

**Never** remove the "Design demo — prepared by AIDTECH Liberia" ribbon until they've signed off and paid for the switch-on.

---

## The opening message (works for all 14)

> Hello **[Business Name]** team! I came across your page on Google Maps — you have great reviews in **[area]**, but I noticed you don't have a standalone website linked yet.
>
> I'm a local web developer at AIDTECH Liberia, and I actually put together a quick sample website for **[Business Name]** so you can see how customers would view your **[menu / rooms / services]** and message you directly on WhatsApp from Google search.
>
> Here is the preview: **[link]**
>
> Let me know if you'd like me to customise it and get it live for you this week!

Each card on the showcase hub has this message **pre-filled with the business's own name and number** — tap the green WhatsApp button on their card.

---

## Per-business angle

| Business | Hook the demo proves | Likely objection | Your answer |
|---|---|---|---|
| **Kaldi's Koffee** | Mobile menu + pre-order for the office run | "We're always full anyway" | "This is for the 7am office run — they order the night before and just collect. And Google now shows us when people search 'coffee near Sinkor'." |
| **Oporto Grill** | 140+ reviews with nowhere to send people | "We're on Facebook" | "Facebook doesn't rank in Google search or Maps. This gives you a page Google indexes, plus table bookings without a phone call." |
| **Authentic Taste** | Catering inquiry form — 10 to 200 guests | "Catering comes from word of mouth" | "It still will — but now the person who hears about you can send a brief at 11pm and you wake up to a qualified lead." |
| **Terracotta** | Daily specials board + reservations | "Our customers are regulars" | "Regulars bring guests. Guests search first. And your specials finally reach people who aren't already in the room." |
| **Afrilodge** | Direct booking, no OTA commission | "Booking.com brings us guests" | "Keep them. This is for repeat and referral guests who'd rather message you — every direct booking saves you the commission." |
| **Diana Hotel** | Room gallery + shuttle booking together | "We already take bookings by phone" | "Phone works until it doesn't. This way an NGO books rooms *and* the RIA shuttle in one message at 2am your time." |
| **Glow Salon & Spa** | Published price list + real appointment slots | "People just walk in" | "Walk-ins still welcome. But the 5.0 rating is doing sales work nobody can see — this makes it actionable." |
| **Màs Beauty & Hair** | Shop + salon in one flow | "We sell on Instagram" | "Instagram is rented land — one algorithm change and your shop disappears. Now you own the storefront, and IG just links to it." |
| **UpStyle Concept Store** | Lookbook + MoMo checkout | "Customers want to touch it" | "They will — in store. This gets them through the door knowing what's on the shelf, and lets regulars re-order without visiting." |
| **Pamper Palace Spa** | Packages + booking | "We're inside a resort, guests find us" | "Resort guests do. The Monrovia market doesn't know you exist — packages are how you sell a half-day, not a single massage." |
| **Lucky Pharmacy** | 24-hour refills + wholesale inquiries | "We're open 24 hours, everyone knows" | "Everyone knows *after* they've driven there. This means the prescription is ready before they leave the house." |
| **Shine Pharmaceuticals** | Formal B2B quotation flow | "We deal with institutions face to face" | "Their procurement teams need documentation before they call. This is the credibility layer that gets you on the shortlist." |
| **Tripologic Mining** | Investor-ready compliance profile | *(already has a WordPress site)* | Reframe: "Your current site doesn't carry your permits, production history or an NDA process. Investors bounce. This fixes that." |
| **IPCLL** | Portfolio + capability statement | "We win work through relationships" | "Relationships open the door; documentation closes the tender. This is the capability statement you can send at 11pm." |

---

## Pricing guide (Liberian market, USD)

Anchor on **outcome**, not hours — the work is already done, which is your leverage.

| Package | What's included | Suggested price |
|---|---|---|
| **Go-live (one-time)** | Domain (.com or .com.lr), real content/photos swap, Google Business Profile link, launch | **$150 – $350** |
| **Content day** | Half-day on site: phone photos, menu/prices, staff sign-off | **$50 – $100** |
| **Care plan (monthly)** | Hosting, small edits, menu/hours updates, uptime check | **$10 – $25 / month** |
| **Google Business Profile optimisation** | Photos, categories, services, review prompts | **$40 – $80** one-time |
| **Wholesale/B2B site (Shine, IPCLL)** | Document portal, catalog updates, quotation workflow | **$400 – $800** |

Bundle hint: "**$250 and it's live this week with your real menu and photos**" converts far better than itemised pricing.

---

## The 30-second phone script

> "Good afternoon, is this the manager at **[Business]?** My name is **[your name]** from AIDTECH Liberia — I'm a web developer here in Monrovia.
>
> I built a sample website for you already, it's live. Can I send it to this WhatsApp number so you can look at it? … Thank you. It's the one with your name at the top — open it and tap the green button, you'll see the message your customers would send you.
>
> If you like it, I can have it live on your own domain this week with your real menu. If not, no problem, keep the preview."

Then **send the link and stop talking**. Let them open it.

---

## Follow-up sequence

| When | Channel | Message |
|---|---|---|
| Day 0 | WhatsApp | The pitch + link |
| Day 3 | WhatsApp | "Did you get a chance to open it? Happy to adjust anything you didn't like." |
| Day 7 | Call | The 30-second phone script |
| Day 14 | WhatsApp | Photo of the demo on your phone, in front of their shop: "Passed by today — this is what it looks like in person." |
| Day 30 | WhatsApp | "I'm closing this preview down to free up space — want me to keep it live for you?" *(urgency, honest)* |

Stop after day 30. Revisit in 3 months — businesses change managers.

---

## What to say when they say yes

1. **Collect materials** — menu/prices, 5–10 photos, logo, exact opening hours, manager's name for the About section.
2. **Swap the content** in `_source/content_*.py` and run `python3 _source/build.py` (or hand the folder to any developer — it's plain HTML).
3. **Buy the domain** — `.com` (~$10–12/yr) or `.com.lr` via a local registrar; point it at GitHub Pages or Vercel.
4. **Remove the demo ribbon** from `_lib.py` (delete the `demo_bar()` call), rebuild, redeploy.
5. **Link the site** in their Google Business Profile → this is the step that makes the phone ring.
6. **Invoice** the go-live, then offer the care plan on the same call.

---

## Ethically, keep this clean

- The sites say **"Design demo — not yet affiliated"** in the top bar. Don't remove it before sign-off — it protects you from a trademark complaint and makes the hand-over feel like a real transition.
- Don't imply you're already working for them in the first message. Say "I put together a sample."
- If they decline, delete the preview if asked. Reputation in Sinkor travels fast.

---

Developed by [AIDTECH Liberia](https://aidtech.42web.io/)
