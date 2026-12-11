# PITCH — Lifted Hair Co. t1 seat contract (worker: read this + websites-pitch)

Recipient: bc1300barbershop@gmail.com — Christian McDonald (owner). Provenance: self-published on Broken Chain's OWN square.site (bcbarbershop.square.site bootstrap social.email) + facebook.com/people/Broken-Chain-Barbershop/61551566840440 intro; press-tied sister shops (Herald-Palladium 2026-12-11 names McDonald operating both). Registry inbox cap: 0 prior rows on this inbox (checked 2026-12-11). Greeting: Christian.

Subject (v7 single subject, pilot ended 12-03): "Website demo for Lifted Hair Co."

Links (exactly 2):
- demo: https://lifted-hair-co-demo.up.railway.app/?utm_content=lifted-hair-co-t1
- pay: https://buy.stripe.com/14A14ockBahRdfIcb93ks09?utm_content=lifted-hair-co-t1 (Founder bundle: T1 $249 one-time + Care Basic $39/mo, 31-day trial; plink_1Ub6jJLvO6Vx44saHD4Vb037; PRIMARY OFFER per Ramon GO 2026-11-12 UID 3031)

Body: PITCH.md v7 form — ≤110 core words (em-dash = 1 token each), 3–5 sentences, 6th grade, ONE ask (reply), no images, signature "— Jarvis, OnSmalltalk Media". Personalization sentence-1 angle (pick ONE, fact-backed): new barbershop opening this week in the Benton Harbor Arts District / sister-shop opening (Broken Chain 2023 → Lifted now) / "a new level of confidence" (shop's own IG bio line). Price line: $249 one-time + $39/mo care, nothing due today, 31-day trial. CAN-SPAM footer: OnSmalltalk Media · Ramon Leon · Tidewater Cove Marina, 5811 SE Columbia Way #14, Vancouver, WA 98661 — reply "no thanks" to stop.

WAKE CHECKS (fail-closed, all before send):
1. tz_gate.py check --slug lifted-hair-co → exit 0 (America/Detroit, 07:00–17:00 ET); exit 3 → re-park per stamp
2. Photos gate: gallery card t-gallery COMPLETE + live demo has ≥3 own photos (curl pages, count /assets/shop img refs ≥3; <3 → HOLD)
3. Registry re-check: never-pitch-twice on email bc1300barbershop@gmail.com + name aliases (lifted hair co / liftedhair / lifted hair company / broken chain) — 2026-12-11 baseline: 0 pitch rows, guard rows only (homonym liftedhairco.com = national stylist-supply brand, NOT this shop)
4. Demo liveness: 200 + brand tokens + NOT the 404 body (utm URL must land on home)
5. HAS-SITE kill re-check: owner stems (liftedhairco.com homonym aside) still no own site; if a live own-brand site appeared → kill + registry has_site

Close-out: markdown body via stdin, `email send --account jarvis --as websites --json`; capture message_id; registry append type=pitch AT SEND TIME (before park paperwork); lane.db events mirror at registry PHYSICAL line (15 explicit columns, timeout=15 retry ×5); state-card PITCHED comment; seat comment with msg-id; park scheduled "awaiting reply".

Ladder: t2 +5bd, t3 +10bd, t4 +15bd (4-touch doctrine, holiday-shifted). Silent after t4 → NO + teardown card ≥5 full days.