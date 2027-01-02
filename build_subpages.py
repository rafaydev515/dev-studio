#!/usr/bin/env python3
import pathlib, shutil
ROOT=pathlib.Path(__file__).parent
PUSH=ROOT.parent/"portfolio-v2-push"
LOGO,STEP="assets/logo.webp","assets/step.webp"
MARI,PHOTO="assets/proj-mariyoozz.webp","assets/proj-photography.webp"
IG="https://www.instagram.com/rafaydev.studio"
WA="https://wa.me/923489623499?text=SITE%20%E2%80%94%20I%20want%20a%20free%20website%20preview%20for%20my%20business"
NAV=[("about.html","About"),("services.html","Services"),("work.html","Work"),("pricing.html","Pricing"),("process.html","Process"),("faq.html","FAQ"),("contact.html","Contact")]

def page(file,title,desc,chapter,hero,lead,body,cta=True):
    nav="".join(f'<a href="{h}"{" class=on" if h==file else ""}>{t}</a>' for h,t in NAV)
    second=f'<a class="btn ghost" href="{WA}" target="_blank" rel="noopener noreferrer">Get free preview</a>' if file=="pricing.html" else '<a class="btn ghost" href="pricing.html">See pricing</a>'
    ctas=f'<div class="ctas stag"><a class="btn" href="{IG}" target="_blank" rel="noopener noreferrer">DM “SITE” <span class="arr">↗</span></a>{second}</div>' if cta else ''
    html=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><script src="assets/theme-init.js"></script>
<title>{title} — Rafay Dev Studio</title><meta name="description" content="{desc}">
<link rel="icon" href="assets/logo.webp"><link rel="canonical" href="https://rafaydev515.github.io/dev-studio/{file}">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self'; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self' https://wa.me"><meta name="referrer" content="strict-origin-when-cross-origin"><meta name="robots" content="index,follow"><meta name="theme-color" content="#041e38">
<meta property="og:type" content="website"><meta property="og:title" content="{title} — Rafay Dev Studio"><meta property="og:description" content="{desc}"><meta property="og:site_name" content="Rafay Dev Studio"><meta property="og:url" content="https://rafaydev515.github.io/dev-studio/{file}"><meta property="og:image" content="https://rafaydev515.github.io/dev-studio/assets/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Rafay Dev Studio — Websites that book customers"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title} — Rafay Dev Studio"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="https://rafaydev515.github.io/dev-studio/assets/og.jpg">
<link rel="stylesheet" href="assets/site.css"></head><body><a class="skip" href="#main">Skip to content</a>
<header><a class="brand" href="index.html"><img src="assets/logo.webp" width="256" height="256" alt="Rafay Dev Studio logo">Rafay <span>Dev Studio</span></a>
<button id="menubtn" type="button" aria-expanded="false" aria-controls="mainnav" aria-label="Open menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
<nav id="mainnav" aria-label="Main">{nav}</nav><button id="themetoggle" aria-label="Toggle light and dark theme" aria-pressed="false" title="Switch to light">☀</button><a class="btn" href="contact.html">Start<span class="sr-only"> project</span> <span class="arr">↗</span></a></header>
<main id="main"><section class="phero"><div class="wrap grid12"><span class="chip stag">Working remotely with UAE and Europe</span>
<p class="eyebrow stag">{chapter}</p><h1 class="stag" style="margin-top:16px">{hero}</h1><p class="lead stag">{lead}</p>{ctas}</div></section>
<div class="marquee" aria-hidden="true"><div class="track">{''.join('<span>Free preview first ✦</span><span>WhatsApp booking ✦</span><span>From AED 199 / €99 ✦</span><span>AI automation ✦</span>' for _ in range(3))}</div></div>
{body}
<section class="dark"><div class="wrap split" style="margin:0"><div><p class="eyebrow">/ Next step</p><h2 style="margin-top:14px">Your business, <em>online</em> this week.</h2>
<p class="lead" style="margin-top:16px">DM “SITE” on Instagram and we will build your free preview. Pay only if you like it.</p></div>
<a class="btn" href="{IG}" target="_blank" rel="noopener noreferrer">DM on Instagram <span class="arr">↗</span></a></div></section></main>
<div id="fab"><button id="topbtn" aria-label="Back to top">↑</button><a class="wa" href="{WA}" target="_blank" rel="noopener noreferrer" aria-label="Message Rafay Dev Studio on WhatsApp"><svg width="26" height="26" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm5.2 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.4-.7-2.9-1.2-4.7-4.1-4.9-4.3-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.4 1.8 2.2 1.2 1.1 2.3 1.5 2.6 1.6.3.1.5.1.7-.1l1-1.2c.2-.3.4-.2.7-.1l2.1 1c.3.2.5.3.6.4 0 .1 0 .7-.2 1.3Z"/></svg></a><a href="{IG}" target="_blank" rel="noopener noreferrer" aria-label="DM Rafay Dev Studio on Instagram"><svg width="26" height="26" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.2c3.2 0 3.6 0 4.9.1 3.3.1 4.8 1.7 4.9 4.9.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 3.2-1.7 4.8-4.9 4.9-1.3.1-1.6.1-4.9.1s-3.6 0-4.8-.1c-3.3-.1-4.8-1.7-4.9-4.9-.1-1.3-.1-1.6-.1-4.8s0-3.6.1-4.8C2.4 4 4 2.4 7.2 2.3 8.4 2.2 8.8 2.2 12 2.2Zm0 3.6a6.2 6.2 0 1 0 0 12.4 6.2 6.2 0 0 0 0-12.4Zm0 10.2a4 4 0 1 1 0-8 4 4 0 0 1 0 8Zm6.4-11.8a1.4 1.4 0 1 0 0 2.9 1.4 1.4 0 0 0 0-2.9Z"/></svg></a></div>
<footer><div class="wrap"><div class="fpanel">
<div><a class="brand" href="index.html"><img src="assets/logo.webp" width="256" height="256" loading="lazy" alt="">Rafay <span>Dev Studio</span></a>
<p style="margin-top:16px;color:rgba(255,255,255,.75);line-height:1.65">Working remotely with UAE and Europe.</p></div>
<div><h4>Studio</h4><a href="about.html">About</a><a href="work.html">Work</a><a href="process.html">Process</a><a href="pricing.html">Pricing</a></div>
<div><h4>Services</h4><a href="services.html">Booking page</a><a href="services.html">Portfolio</a><a href="services.html#automation">WhatsApp AI chatbot</a><a href="services.html#automation">AI automation</a><a href="services.html">Care plan</a></div>
<div><h4>Contact</h4><a href="{IG}" target="_blank" rel="noopener noreferrer">Instagram</a><a href="{WA}" target="_blank" rel="noopener noreferrer">WhatsApp · +92 348 9623499</a><a href="faq.html">FAQ</a><a href="contact.html">Start a project</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a></div></div>
<p class="legal">© 2026 Rafay Dev Studio · Free preview first, pay only if you like it.</p></div></footer>
<script src="assets/site.js"></script>
</body></html>"""
    (ROOT/file).write_text(html); (PUSH/file).write_text(html); print(file,len(html))
def acc(items):
    return '<div class="acc">'+''.join(f'<div class="row{" open" if i==0 else ""}"><button aria-expanded="{"true" if i==0 else "false"}"><span class="n">0{i+1}</span><h3>{t}</h3><span class="plus">+</span></button><div class="body">{b}</div></div>' for i,(t,b) in enumerate(items))+'</div>'
def cards(items,cls="card"):
    return '<div class="grid3">'+''.join(f'<article class="{cls} reveal"><span class="num">0{i+1}</span><h3>{t}</h3><p>{b}</p></article>' for i,(t,b) in enumerate(items))+'</div>'

page("about.html","About","Rafay Dev Studio builds WhatsApp booking websites, portfolios and AI automation for local businesses in UAE and Europe.","/ 01 About",
"Small studio, <em>honest</em> work.","We are a new studio, so we earn trust the simple way: you see your website before you pay for it. No invented reviews, licences or guarantees.",
f"""<section><div class="wrap"><div class="split"><div><p class="eyebrow">/ Who we are</p><h2 style="margin-top:14px">Built for businesses that live on <em>WhatsApp</em></h2></div>
<p class="lead">Cleaners, salons, detailers, cafés, makeup artists and photographers — if your customers message you to book, your website should make that one tap.</p></div>
{cards([("Preview first","We build a free preview of your site. You pay only if you like it — that is the whole pitch."),
("Checked on phones","Every page is tested at real phone widths (360px and 412px) before you see it. No overlapping text, no cut-off buttons."),
("Direct care","You talk to the person who built it. Small changes, fast turnaround, plain language — Working remotely with UAE and Europe. English and Roman Urdu friendly.")])}</div></section>
<section class="dark"><div class="wrap"><p class="eyebrow">/ Proof, not promises</p><h2 style="margin:16px 0 20px">First client site is <em>live</em></h2>
<p class="lead">Step &amp; Style Cleaning (UAE) runs on a booking site we built — services, prices and WhatsApp booking in one link. Lighthouse measured on the live site: Performance 91, Accessibility 98, Best Practices 96, SEO 100.</p>
<div class="ctas" style="margin-top:28px"><a class="btn" href="https://stepnstylecleaning.web.app" target="_blank" rel="noopener noreferrer">Visit live site ↗</a><a class="btn ghost" href="work.html">See our work</a></div></div></section>""")

svc=[("WhatsApp Booking Page — AED 199 / €99","Your services, prices and one-tap WhatsApp booking in a single link for your Instagram bio. Sticky header, service cards that preselect the booking, call and email buttons."),
("Portfolio Website — AED 199 / €99","Show your work properly: gallery, services, prices and a contact path that ends in a message, not a dead form."),
("Care Plan — AED 19/mo","Small changes handled for you: price updates, new photos, opening hours. Bigger changes are quoted before we start, never after.")]
ai=[("WhatsApp AI Chatbot — from AED 399 + 99/mo","Answers customers on the official WhatsApp Business Platform using only your approved prices and answers. Sends work pictures, collects booking details, hands over to you when a human is needed."),
("Booking Automation — from AED 399 + 99/mo","Checks your live availability before confirming, holds the slot while the customer decides, and sends a reminder before the appointment. No double-bookings."),
("Lead Follow-Up — from AED 399 + 99/mo","Follows up once or twice with people who enquired but did not book, then stops. Only contacts who messaged you first — no cold spam."),
("Review Requests — add-on, quoted","After a completed job, one polite message asking for a Google review with your review link."),
("FAQ Auto-Reply — add-on, quoted","Instant answers to your most-asked questions — hours, areas, payment methods — using answers you approve.")]
page("services.html","Services","Booking pages and portfolios from AED 199 / €99. WhatsApp AI chatbot and automation from AED 399 + AED 99/mo.","/ 02 Services",
"Everything you need to <em>sell</em> online.","Public prices, no hidden fees. Opening offers are quoted privately in DM.",
f"""<section><div class="wrap"><div class="split"><div><p class="eyebrow">/ Websites</p><h2 style="margin-top:14px">Websites that <em>book</em></h2></div>
<p class="lead">Mobile-first, fast on phone data, checked at 360px and 412px before delivery.</p></div>{acc(svc)}</div></section>
<section id="automation"><div class="wrap"><div class="split"><div><p class="eyebrow">/ AI automation</p><h2 style="margin-top:14px">Replies and bookings, <em>handled</em></h2></div>
<p class="lead">Built on the official WhatsApp Business Platform. Meta template-message fees are extra at cost. Automation only messages people who contacted you.</p></div>{acc(ai)}</div></section>""")

page("work.html","Work","Live client work and labelled concept demos by Rafay Dev Studio.","/ 03 Work",
"Built for local <em>brands</em>.","One live client site and clearly labelled concept demos. We do not dress concepts up as clients.",
f"""<section><div class="wrap"><div class="grid3">
<article class="wcard reveal"><img src="assets/step.webp" width="1100" height="688" loading="lazy" alt="Step and Style Cleaning website"><div class="in"><span class="idx">01 · LIVE CLIENT</span><h3>Step &amp; Style Cleaning</h3><p>UAE cleaning booking site — services, prices, WhatsApp booking, payment methods.</p><div class="tags"><span>Cleaning</span><span>WhatsApp booking</span></div><p style="margin-top:18px"><a class="btn" href="https://stepnstylecleaning.web.app" target="_blank" rel="noopener noreferrer">Visit live ↗</a></p></div></article>
<article class="wcard reveal"><img src="assets/proj-mariyoozz.webp" width="800" height="500" loading="lazy" alt="Mariyoozz Makeover booking website screenshot"><div class="in"><span class="idx">02 · CONCEPT DEMO</span><h3>Mariyoozz Makeover</h3><p>Beauty booking concept with glass header, services and WhatsApp reservations.</p><div class="tags"><span>Salon</span><span>Concept</span></div><p style="margin-top:18px"><a class="btn ghost dark" href="https://rafaydev515.github.io/rafay-portfolio/demos/mariyoozz-makeover-v2.html" target="_blank" rel="noopener noreferrer">View demo ↗</a></p></div></article>
<article class="wcard reveal"><img src="assets/proj-photography.webp" width="800" height="500" loading="lazy" alt="Photography portfolio concept demo screenshot"><div class="in"><span class="idx">03 · CONCEPT DEMO</span><h3>Photography Portfolio</h3><p>Sample portfolio concept — galleries, packages and one-tap WhatsApp enquiry. Not a client site.</p><div class="tags"><span>Photography</span><span>Concept</span></div><p style="margin-top:18px"><a class="btn ghost dark" href="{WA}" target="_blank" rel="noopener noreferrer">Ask for a demo like this ↗</a></p></div></article>
<article class="wcard reveal"><img src="assets/cleaning.webp" width="800" height="500" loading="lazy" alt="UAE Cleaning Concept demo"><div class="in"><span class="idx">04 · CONCEPT DEMO</span><h3>UAE Cleaning Concept</h3><p>Dubai/Sharjah/Ajman cleaning booking concept — tabs, sample prices, WhatsApp form. Concept only — not a client site, sample prices.</p><div class="tags"><span>Cleaning · UAE</span><span>Concept</span></div><p style="margin-top:18px"><a class="btn ghost dark" href="demos/uae-cleaning-concept.html">View demo ↗</a></p></div></article>
<article class="wcard reveal"><div class="in"><span class="idx">05 · CONCEPT DEMO</span><h3>UAE Salon & Makeup Concept</h3><p>Home-service beauty concept — hair, makeup and skin packages with WhatsApp booking. Concept only — not a client site, sample prices.</p><div class="tags"><span>Salon · UAE</span><span>Concept</span></div><p style="margin-top:18px"><a class="btn ghost dark" href="demos/uae-salon-makeup-concept.html">View demo ↗</a></p></div></article>
<article class="wcard reveal"><img src="assets/cafe.webp" width="800" height="500" loading="lazy" alt="UAE Café Concept demo"><div class="in"><span class="idx">06 · CONCEPT DEMO</span><h3>UAE Café Concept</h3><p>Abu Dhabi café concept — menu, cakes and WhatsApp ordering in one link. Concept only — not a client site, sample prices.</p><div class="tags"><span>Café · UAE</span><span>Concept</span></div><p style="margin-top:18px"><a class="btn ghost dark" href="demos/uae-cafe-concept.html">View demo ↗</a></p></div></article>
<article class="wcard reveal"><img src="assets/barber.webp" width="800" height="500" loading="lazy" alt="Europe Hair Salon Concept demo"><div class="in"><span class="idx">07 · CONCEPT DEMO</span><h3>Europe Hair Salon Concept</h3><p>Rotterdam salon concept — cuts, colour and care with clear sample prices. Concept only — not a client site, sample prices.</p><div class="tags"><span>Hair · Europe</span><span>Concept</span></div><p style="margin-top:18px"><a class="btn ghost dark" href="demos/europe-hair-salon-concept.html">View demo ↗</a></p></div></article>
<article class="wcard reveal"><img src="assets/carwash.webp" width="800" height="500" loading="lazy" alt="Europe Car Wash Concept demo"><div class="in"><span class="idx">08 · CONCEPT DEMO</span><h3>Europe Car Wash Concept</h3><p>Rotterdam car wash/detailing concept — packages by vehicle size, WhatsApp booking. Concept only — not a client site, sample prices.</p><div class="tags"><span>Car wash · Europe</span><span>Concept</span></div><p style="margin-top:18px"><a class="btn ghost dark" href="demos/europe-carwash-concept.html">View demo ↗</a></p></div></article>
<article class="wcard reveal"><div class="in"><span class="idx">09 · CONCEPT DEMO</span><h3>Europe Café Concept</h3><p>Amsterdam café concept — brunch menu and table reservations on WhatsApp. Concept only — not a client site, sample prices.</p><div class="tags"><span>Café · Europe</span><span>Concept</span></div><p style="margin-top:18px"><a class="btn ghost dark" href="demos/europe-cafe-concept.html">View demo ↗</a></p></div></article>
</div></div></section>""")

def price_card(name,price,per,items,hot=False):
    lis="".join(f"<li>{i}</li>" for i in items)
    return f'<article class="card reveal"{" style=border:2px solid var(--gold)" if hot else ""}><span class="num">{name}</span><div class="price">{price} <small>{per}</small></div><ul>{lis}</ul><a class="btn" href="{IG}" target="_blank" rel="noopener noreferrer">DM “SITE” ↗</a></article>'
page("pricing.html","Pricing","Public pricing: booking page AED 199 / €99, AI automation from AED 399 + AED 99/mo, care AED 19/mo.","/ 04 Pricing",
"Public prices, <em>no</em> hidden fees.","Free preview first. Opening offers for new markets are quoted privately in DM.",
f"""<section><div class="wrap"><div class="grid3">
{price_card("BOOKING PAGE / PORTFOLIO","AED 199 / €99","one-time",["Services and prices upfront","One-tap WhatsApp booking","Mobile-first, phone-tested","Free preview before you pay"],True)}
{price_card("AI AUTOMATION","AED 399","setup + AED 99/mo",["WhatsApp AI chatbot","Live availability checks","Booking reminders","Human handover anytime"])}
{price_card("CARE PLAN","AED 19","/ month",["Price and photo updates","Opening-hours changes","Small fixes handled","Bigger work quoted first"])}
</div><p class="lead" style="margin-top:34px">Meta template-message fees for AI automation are extra at cost. Domain and paid hosting, if you want them, are in your name at cost — we tell you before anything is bought.</p></div></section>""")

steps=[("DM “SITE”","Tell us your business, city and services on Instagram. Two minutes, no forms."),
("Free preview","We build a preview of your site — usually within 48 hours — and send you the link."),
("You check it on your phone","Tap through it like a customer. Ask for changes; small fixes are part of the deal."),
("Pay only if you like it","Bank transfer. Then we put it live on your link and hand over the files."),
("Grow with automation","When messages pile up, add the WhatsApp AI chatbot and booking automation.")]
page("process.html","Process","How it works: DM, free preview, phone check, pay only if you like it, go live.","/ 05 Process",
"From DM to live, <em>step by step</em>.","No deposits to see your site. The preview comes first, every time.",
'<section><div class="wrap"><ol class="steps">'+''.join(f'<li class="reveal"><b>{i+1}</b><div><h3>{t}</h3><p>{b}</p></div></li>' for i,(t,b) in enumerate(steps))+'</ol></div></section>')

faqs=[("How much does a website cost?","AED 199 in the UAE or €99 in Europe for a booking page or portfolio. Opening offers for new markets are quoted privately in DM. AI automation starts at AED 399 setup + AED 99/mo."),
("Do I pay before seeing anything?","No. We build a free preview first. You pay only if you like it."),
("Can I change prices later?","Yes. Small changes are covered by the AED 19/mo care plan, or quoted per change. Bigger redesigns are quoted before we start."),
("How do I pay?","Bank transfer. We confirm the amount in writing before you send anything."),
("Will it work on phones?","That is the point. Every page is checked at 360px and 412px phone widths plus desktop before delivery."),
("Does the AI chatbot invent prices?","No. It answers only from your approved price list and answers. Anything outside that goes to you — human handover is built in."),
("Do I own my website?","Yes. After payment we hand over the files and transfer the site to your account where the platform allows it.")]
page("faq.html","FAQ","Answers on pricing, free previews, payment, phone testing and AI chatbot guardrails.","/ 06 FAQ",
"Questions, <em>answered</em>.","Anything else, DM us — a human replies.",
f'<section><div class="wrap">{acc(faqs)}</div></section>')

page("contact.html","Contact","Start a project: DM SITE on Instagram @rafaydev.studio. Free preview first.","/ 07 Contact",
"Start with one <em>message</em>.","DM “SITE” with your business and city. We reply with next steps and build your free preview.",
f"""<section><div class="wrap">{cards([("Instagram or WhatsApp","Fastest route. DM @rafaydev.studio or WhatsApp +92 348 9623499 with “SITE”, your business type and city."),
("What to send","Your services, prices if you have them, and your Instagram or Google listing. Photos help but are not required for the preview."),
("What happens next","Free preview link, usually within 48 hours. Pay only if you like it.")])}
<div class="ctas" style="margin-top:34px"><a class="btn" href="{IG}" target="_blank" rel="noopener noreferrer">Open Instagram ↗</a><a class="btn" href="{WA}" target="_blank" rel="noopener noreferrer">Message on WhatsApp ↗</a><a class="btn ghost dark" href="work.html">See work</a></div></div></section>""")

page("privacy.html","Privacy","Privacy policy for Rafay Dev Studio website and client projects.","/ Legal",
"Privacy, <em>plainly</em>.","What we collect, why, and what we never do.",
"""<section><div class="wrap prose">
<h2>What this site collects</h2><p>This portfolio is a static website. It sets no advertising cookies and runs no analytics trackers. Your browser may store nothing beyond what GitHub Pages needs to serve the page.</p>
<h2>When you message us</h2><p>If you DM us on Instagram or WhatsApp, we see what you send: your business details, services and prices. We use it only to build your preview and deliver your project. We do not sell or share it.</p>
<h2>Client websites and AI automation</h2><ul><li>Booking details your customers send go to you, the business owner.</li><li>AI automation only messages people who contacted your business first.</li><li>Conversation data is used to answer and book — not sold, not used for ads.</li></ul>
<h2>Your choices</h2><p>Ask us anytime to delete project files or messages we hold for you, and we will confirm when done. Contact: Instagram @rafaydev.studio or WhatsApp +92 348 9623499.</p>
<p>Last updated 28 December 2026.</p></div></section>""",cta=False)

page("terms.html","Terms","Terms for Rafay Dev Studio websites, care plans and AI automation.","/ Legal",
"Terms, <em>plainly</em>.","The deal, written down before money moves.",
"""<section><div class="wrap prose">
<h2>Free preview</h2><p>We build a preview at no cost. If you do not proceed, you owe nothing and the preview is removed.</p>
<h2>Prices and payment</h2><ul><li>Booking page / portfolio: AED 199 (UAE) or €99 (Europe), one-time.</li><li>AI automation: from AED 399 setup + AED 99/month. Meta template-message fees are extra at cost.</li><li>Care plan: AED 19/month for small changes. Bigger work is quoted and approved before it starts.</li><li>Payment by bank transfer, amount confirmed in writing first.</li></ul>
<h2>Ownership and handover</h2><p>After payment, the website files are yours and we transfer the site to your account where the platform allows. Domains bought for you are registered in your name.</p>
<h2>Honest content</h2><p>We only publish claims you confirm — licences, prices, opening hours. If a claim cannot be confirmed, it does not go on your site.</p>
<h2>Cancellation</h2><p>Care and automation plans can be cancelled monthly. Setup fees for completed work are not refundable; undelivered work is.</p>
<p>Last updated 28 December 2026.</p></div></section>""",cta=False)

page("404.html","Page not found","That page does not exist. Head back to Rafay Dev Studio home.","/ 404",
"Lost? <em>Head home.</em>","That page does not exist — but your free preview still does.",
'<section><div class="wrap"><div class="ctas"><a class="btn" href="index.html">Back to home ↗</a><a class="btn ghost dark" href="services.html">See services</a></div></div></section>',cta=False)

for _a in ["site.css","site.js","home.js","theme-init.js","logo.webp","step.webp","step-mobile.webp","proj-mariyoozz.webp","proj-photography.webp","proj-jts.webp","cleaning.webp","cafe.webp","barber.webp","carwash.webp","booking-phone.webp","og.jpg"]:
    (PUSH/"assets").mkdir(exist_ok=True); shutil.copyfile(ROOT/"assets"/_a,PUSH/"assets"/_a)
shutil.copyfile(ROOT/"index.html",PUSH/"index.html"); shutil.copyfile(ROOT/"build_subpages.py",PUSH/"build_subpages.py")
pages=["","about.html","services.html","work.html","pricing.html","process.html","faq.html","contact.html","privacy.html","terms.html"]
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>https://rafaydev515.github.io/dev-studio/{p}</loc></url>' for p in pages)+'</urlset>\n'
(ROOT/"sitemap.xml").write_text(sm); (PUSH/"sitemap.xml").write_text(sm); print("sitemap",len(sm))
