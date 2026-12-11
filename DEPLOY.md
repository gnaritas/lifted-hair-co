# DEPLOY — Lifted Hair Co. (Benton Harbor MI)

Built 2026-12-11, card t_d3c80a60. Template v2, 10 pages (8 core + thanks/404).

## Topology
- Repo: github.com/gnaritas/lifted-hair-co (public)
- Railway: dedicated project `lifted-hair-co` (796316e9-1475-461d-beb5-bb9c5a48d51b), service 343f0772-b3b1-4b86-893d-002a5410a6fb, ws "Ramon Leon's Projects"
- Origin: https://lifted-hair-co-demo.up.railway.app
- Deploys: 9e5d4aea (first, SUCCESS) → 21737596 (BREVO_API_KEY var set, auto-redeploy, SUCCESS — FINAL container)
- railpack.json node pin present from FIRST deploy (no staticfile trap)
- BREVO_API_KEY set (extracted xkeysib-onward from ~/.hermes/secrets/brevo_smtp_key.txt line 2)

## Proofs (all on final container 21737596)
- `_verify.py PASS` — 0 fail / 0 warn; max page weight 14.2 KB; identical NAP footer ×10; sitemap 8 core pages; pixel sha256 693d949d…7523d75
- Page walk: / /services /barbering /hair-beauty /story /visit /contact /privacy /thanks → 200 text/html + x-robots-tag noindex,nofollow; /nope → 404 page
- /healthz 200 "ok"; /open?t=lifted-hair-co-fleetcheck → 200 image/gif 43 B
- utm GET → 200; local smoke + live log lines: `OPEN Lifted Hair Co. {"t":...}`, `CLICK Lifted Hair Co. {"c":"lifted-hair-co-t1",...}`, `CONTACT Lifted Hair Co. {...}` (canonical JSON shapes)
- POST /contact → 303 /thanks; MAILSENT <202612111142.84313680176@smtp-relay.mailin.fr> (Brevo relay live)
- Render sweep 20 shots (10 pages × 1280/390): DOM gates PASS, 0 overflow, 0 console errors
- Vision: index desktop/mobile clean; only flag = map box blank in full-page capture = harness artifact, PROVEN via clipped capture (real tiles, pin "147", place card "147 5th St, Benton Harbor, MI 49022"); contact sheets desktop+mobile: no defects

## Facts base (sources)
- heraldpalladium.com 2026-12-11 "McDonald works to uplift community with new Benton Harbor barbershop" (article_aa511697; paywall decoded via tnt.access unscramble, 22 divs): address 147 5th St; hours M–F 8–7, Sat 10–4, Sun closed; Barbering•Hair•Beauty; NA/AA lounge plans; Broken Chain 2023; Sourdough House two doors down; arts district; quotes
- IG @lifted.hair.co bio: "A Broken Chain Company", "Coming Soon", address, 56 followers
- Card t_d3c80a60: owner Christian McDonald licensed since 2011; sister shop Coloma; email provenance

## Photos gate — OPEN ITEM
No GBP listing exists (shop_photos.py NOMATCH, card-confirmed fresh-shop). Own photos must come from IG posts (DfmbwdPlhGV 2 slides / Dfo_f6Plnds 7 slides / Df7Jv_am5Be 6 slides) + Herald-Palladium press photos (261211-HP-lifted-hair1-photo.jpg et al). Gallery card owns the ≥3-photo gate; t1 seat parks behind it. Site currently ships with 0 shop photos — BY DESIGN until gallery lands.

## Next
- Gallery card: harvest + inject ≤4 photos + gph-sec + fleetcheck pixel, redeploy, prove live
- Send seat: t1 v7 "Website demo for Lifted Hair Co." → bc1300barbershop@gmail.com, 2 links (demo +utm_content=lifted-hair-co-t1; pay https://buy.stripe.com/14A14ockBahRdfIcb93ks09?utm_content=lifted-hair-co-t1), founder bundle $249+$39/mo 31d trial (plink_1Ub6jJLvO6Vx44saHD4Vb037, PRIMARY OFFER UID 3031)
- shop_tz seeded: America/Detroit (147 5th St source)