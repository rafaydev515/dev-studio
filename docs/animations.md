# Reusable Animation Library — Rafay Dev Studio
Patterns studied from reference, rebuilt original. Easing default cubic-bezier(.22,1,.36,1). Always respect prefers-reduced-motion.
| Pattern | Trigger | Duration/Easing | Reuse notes |
|---|---|---|---|
| Loader disc+progress | page load | fade .5s | hide on load+450ms, pointer-events none |
| Glass pill header | fixed | blur16 saturate1.5 | rgba navy .72, 1px white .18 |
| Hero crossfade | auto | 14s, 2 imgs offset 7s | opacity keyframes 0/42/50/92% |
| Hero stagger rise | load | .8s, delays .12 steps | translateY28→0 |
| Pull-cord theme | click/drag | cord height .3s | toggles body.light, ring handle |
| Marquee ribbon | auto | 30s linear infinite | duplicate track x4, mask edges, tilt ±2deg |
| Scroll reveal | IntersectionObserver .15 | .7s | translateY26→0, unobserve optional |
| Polaroid fan | static/hover | rotate -6/2/6, overlap -18px | white frame padding-bottom 34 |
| Sticky index | scroll IO rootMargin -40/-50% | instant class | active item gold |
| Glass cards | hover lift | .3s | backdrop blur12, even translateY26 desktop |
| Accordion + cursor preview | click; mousemove desktop | preview .25s rotate-3 | fixed img follows cursor+24/-90, hide hover:none |
| Score rings | IO .5 | conic-gradient --p 1.2s | set --p=--v on intersect |
| 3D work tilt | mousemove | perspective900 rotateY±5 rotateX∓4 | reset on leave |
| FAQ/CTA/footer glass | reveal | .7s | backdrop blur16 |
Snippets: see index.html style/script (search stag, cord, preview, wcard tilt, ring, marquee, reveal, loader). Copy tokens: --gold, --deep; change per brand.

## Added 2026-12-28 comparison pass
Scrollspy side-index + nav, animated counters (rAF easeOutCubic 1.1s), header shrink on scroll, marquee pause-on-hover, names/divider marquees, polaroid hover straighten, flagship device tabs (max-width .55s) + floating glass callouts, services hover-expand desktop, staggered reveals (IO .05), back-to-top + DM FAB, scroll cue.
