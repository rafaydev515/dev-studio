# Reference study — red-apple-kizil.vercel.app (patterns only, navy/gold ours)
Studied 2026-12-28 via browser (desktop screenshots, all sections) + text fetch.
## Sections in order
1 Loader: black, glowing monogram, tracked micro-label, thin progress, fade. Ours: navy, gold R disc, short, reduced-motion skip.
2 Floating pill header: detached glass pill, logo left, centred nav active pill, CTA pill w/ arrow chip, fixed. Ours: navy glass, gold CTA.
3 Hero: photo backdrop crossfade, bottom-left oversized tight headline, one italic-serif accent word, para, dual pill CTAs, pull-cord theme novelty (skip cord; keep toggle optional—skip for perf). Ours: human dev/cleaning imagery, gold italic accent.
4 Proof band dark: curved 3D marquee thumbnails, 4 stats, client marquee. Ours: marquee of demo thumbs; HONEST stats only (48h preview, 1 link, 0 apps to install, UAE+Europe); service marquee not fake clients.
5 Overview: eyebrow, centred heading, polaroid fan, service chips, 4-col info grid hairlines. Ours: what/who/where/how.
6 Differentiators: sticky numbered index left, glass cards masonry over blurred backdrop, icon tile, tags. Ours: 6 cards.
7 Services cream: huge heading + right para, accordion rows expand hover, cursor-following preview, arrow fill. Ours: light band, gold; touch = tap expand, no cursor preview mobile.
8 Flagship dark: radial glow, browser mockup, device tabs, glass callouts, score rings. Ours: Step&Style live site mockup, honest Lighthouse of that site (91/98/96/100 measured 2026-12-26) labelled.
9 Work: blueprint grid, diagonal 3D ribbon cards settle, index numerals, metrics, tags. Ours: Step&Style (live client), Mariyoozz (concept demo labelled), JTS/photography demos labelled concept. No invented metrics.
10 Testimonials: globe+quote card. Ours: REPLACE honest proof — live client site, process guarantees (preview first, pay if like), no fake reviews.
11 FAQ: heading left, accordion card right, marquee divider.
12 CTA dark: gradient accent word, glass next-steps card, dotted texture.
13 Footer: photo bg, frosted glass panel columns, legal pill, back-to-top, chat FAB.
## System
Type: heavy grotesque display tight, italic serif accent, uppercase mono eyebrows. Pills everywhere, 20-28px card radii, glass blur, hairlines, alternating bands, 120px rhythm, numbered /02 markers, scroll reveals, marquees, hover lifts. Reduced-motion respected.
Colours OURS: navy #062a4d/#041e38, gold #d4a017/#ffd21f accent sparingly, cream-light #f7f3ea bands, ink #101828.

## Design upgrade 2026-12-30
Rafay list applied: visual hierarchy, 12-column grid, modular type scale, one accent (gold), WebGL hero shader, staggered reveal, scroll-linked motion (progress + parallax), micro-interactions, colour blocking (navy/cream/gold), oversized display type, depth layering (interpreted from "depth clearing"), scroll parallax, cinematic lighting (interpreted from "cinematic lightning"). Shared system in index.html + build_subpages.py CSS/JS (marker RDS-DESIGN-2026-12-30); subpages inherit tokens/grid/type/accent/reveal/parallax/WebGL page-hero. No new dependencies, CSP meta added, JSON-LD stray-script bug fixed, build_subpages.py f-string brace bug fixed.
