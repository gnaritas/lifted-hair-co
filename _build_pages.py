#!/usr/bin/env python3
"""Lifted Hair Co. (Benton Harbor MI) — template-v2 page generator, 2026-12-11, card t_d3c80a60.
Facts sources: heraldpalladium.com article aa511697 (2026-12-11, Lauren Rice / HP staff + Don Campbell photos),
card t_d3c80a60 verified-facts, IG @lifted.hair.co bio. No invented hours/phone/menu prices."""
import os, json

ORIGIN = "https://lifted-hair-co-demo.up.railway.app"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")
os.makedirs(OUT, exist_ok=True)

NAME = "Lifted Hair Co."
ADDR = "147 5th St"
CITY = "Benton Harbor"
REGION = "MI"
ZIP = "49022"
HOURS = [("Monday–Friday", "8am–7pm"), ("Saturday", "10am–4pm"), ("Sunday", "closed")]
IG = "https://www.instagram.com/lifted.hair.co/"
IG_HANDLE = "@lifted.hair.co"

def amp(s):
    return s.replace("&", "&amp;")

FOOTER = f'''<footer class="foot">
<div class="wrap footgrid">
  <div>
    <p class="footbrand">Lifted Hair Co.</p>
    <p class="footline">Barbershop &amp; salon &middot; {ADDR}<br>{CITY}, {REGION} {ZIP}</p>
    <p class="footline"><a href="{IG}">Instagram {IG_HANDLE}</a></p>
  </div>
  <div>
    <p class="foothead">Hours</p>
    <p class="footline">Monday&ndash;Friday 8am&ndash;7pm</p>
    <p class="footline">Saturday 10am&ndash;4pm &middot; Sunday closed</p>
  </div>
  <div>
    <p class="foothead">On this site</p>
    <p class="footline"><a href="/services">Services</a><br><a href="/story">Our story</a><br><a href="/visit">Visit</a><br><a href="/contact">Contact</a><br><a href="/privacy">Privacy</a></p>
  </div>
</div>
<p class="footline copy">&copy; 2026 Lifted Hair Co. &middot; Benton Harbor, Michigan</p>
</footer>'''

NAV_LINKS = [("/", "Home"), ("/services", "Services"), ("/story", "Our Story"), ("/visit", "Visit"), ("/contact", "Contact")]

def header(cur):
    links = []
    for href, label in NAV_LINKS:
        on = ' aria-current="page" class="on"' if href == cur else ""
        links.append(f'<a href="{href}"{on}>{label}</a>')
    return f'''<header class="top">
<div class="wrap topwrap">
  <a class="brand" href="/"><span class="lift" aria-hidden="true"></span>Lifted Hair Co.</a>
  <nav class="nav" aria-label="Main">{''.join(links)}</nav>
</div>
</header>'''

def page(fname, cur, title, desc, body, ld, ogdesc=None):
    ogdesc = ogdesc or desc
    util = fname in ("404.html", "thanks.html")
    og = "" if util else f'''<meta property="og:title" content="{amp(title)}">
<meta property="og:description" content="{amp(ogdesc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{ORIGIN}{('/' if fname=='index.html' else '/'+fname[:-5])}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta name="twitter:card" content="summary_large_image">
'''
    path = "/" if fname == "index.html" else "/" + fname[:-5]
    doc = f'''<!-- BUILT-2026-12-11 -->
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{amp(title)}</title>
<meta name="description" content="{amp(desc)}">
<meta name="robots" content="noindex, nofollow">
{og}<link rel="canonical" href="{ORIGIN}{path}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{header(cur)}
<main id="main">
{body}
</main>
{FOOTER}
</body>
</html>
'''
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", fname)

def ldjson(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, separators=(",", ":")) + "\n</script>"

def crumb(*items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + p} for i, (p, n) in enumerate(items)]}

SALON_LD = {"@context": "https://schema.org", "@type": "BeautySalon", "@id": ORIGIN + "/#salon",
    "name": "Lifted Hair Co.",
    "description": "Barbershop and salon at 147 5th St in the Benton Harbor Arts District — barbering, hair and beauty, opening December 2026, from the team behind Broken Chain Barbershop in Coloma.",
    "address": {"@type": "PostalAddress", "streetAddress": ADDR, "addressLocality": CITY,
                 "addressRegion": REGION, "postalCode": ZIP, "addressCountry": "US"},
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "19:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Saturday"], "opens": "10:00", "closes": "16:00"}],
    "url": ORIGIN + "/",
    "sameAs": [IG]}

MAP = f'''<div class="mapbox"><iframe title="Map showing Lifted Hair Co. at {ADDR}, {CITY}, {REGION} {ZIP}" src="https://www.google.com/maps?q={ADDR}+{CITY}+{REGION}+{ZIP}&output=embed" loading="eager" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>'''

# ---------------- index ----------------
page("index.html", "/",
    "Barbering, Hair & Beauty — Lifted Hair Co., Benton Harbor MI",
    "Lifted Hair Co. is a barbershop and salon at 147 5th St in the Benton Harbor Arts District — barbering, hair and beauty, opening December 2026. Mon–Fri 8am–7pm, Sat 10am–4pm.",
    f'''<section class="hero">
  <div class="wrap herogrid">
    <div>
      <p class="kicker">Benton Harbor Arts District &middot; {ADDR} &middot; opening December 2026</p>
      <h1>A new level<br>of confidence.</h1>
      <p class="lede">Lifted Hair Co. is a barbershop and salon on 5th Street in downtown Benton Harbor &mdash; barbering, hair and beauty in the heart of the Benton Harbor Arts District, opening this week from Christian McDonald, a Benton Harbor native and licensed barber since 2011.</p>
      <p class="ctas"><a class="btn" href="/services">See services</a> <a class="btn btn-ghost" href="/visit">Plan a visit</a></p>
      <p class="note" style="margin-top:12px">Questions? <a href="/contact">Send the shop a note</a> &middot; <a href="{IG}">Instagram {IG_HANDLE}</a></p>
    </div>
    <div class="chairart" aria-hidden="true">
      <svg viewBox="0 0 200 220" class="chair" role="img" aria-label="Stylized barber chair with an upward lift arrow">
        <path d="M100 8 L128 52 L112 52 L112 84 L88 84 L88 52 L72 52 Z" fill="#c2913a" stroke="#1c1913" stroke-width="5" stroke-linejoin="round"/>
        <rect x="52" y="96" width="96" height="26" rx="8" fill="#1e4d38" stroke="#1c1913" stroke-width="5"/>
        <rect x="60" y="122" width="18" height="44" rx="6" fill="#1e4d38" stroke="#1c1913" stroke-width="5"/>
        <rect x="122" y="122" width="18" height="44" rx="6" fill="#1e4d38" stroke="#1c1913" stroke-width="5"/>
        <rect x="44" y="166" width="112" height="16" rx="8" fill="#c2913a" stroke="#1c1913" stroke-width="5"/>
        <circle cx="100" cy="200" r="9" fill="#1c1913"/>
      </svg>
    </div>
  </div>
</section>

<section class="strip"><div class="wrap stats">
  <div><b>8&ndash;7</b><span>Monday&ndash;Friday</span></div>
  <div><b>10&ndash;4</b><span>Saturday</span></div>
  <div><b>5th St</b><span>Benton Harbor Arts District</span></div>
</div></section>

<section class="sect"><div class="wrap">
  <h2>What's at Lifted</h2>
  <div class="cards3">
    <article class="card"><h3>Barbering</h3><p>A barbershop in the Arts District run by a Benton Harbor native who has been licensed since 2011. Getting the right hair cut or style can boost confidence &mdash; that is the chair's job here.</p><p><a class="more" href="/barbering">See barbering &rarr;</a></p></article>
    <article class="card"><h3>Hair &amp; Beauty</h3><p>A salon and barbershop under one roof &mdash; hair cuts and styles from barbers and hairstylists, plus the beauty side of the shop. High ceilings, broad windows, and chairs up front.</p><p><a class="more" href="/hair-beauty">See hair &amp; beauty &rarr;</a></p></article>
    <article class="card"><h3>The culture</h3><p>&ldquo;The biggest thing that sets us apart is the culture we create.&rdquo; A shop built on recovery, community, and lifting people up &mdash; the same spirit as Broken Chain in Coloma.</p><p><a class="more" href="/story">Read the story &rarr;</a></p></article>
  </div>
</div></section>

<section class="sect sect-alt"><div class="wrap split">
  <div>
    <h2>Chains broken, lifts given</h2>
    <p>Both Broken Chain and Lifted take their names from owner Christian McDonald's own experiences. After breaking the chains of addiction and lifting himself out of the struggle, McDonald set out to lift others out of that same struggle &mdash; and to build a shop where the chair is also a source of structure, love, and care.</p>
    <div class="quote"><p>&ldquo;After I broke the chains of addiction, I lifted myself out of the struggle and that's what I wanted to dedicate this to. Lifting others out of that same struggle I was in.&rdquo;</p><cite>Christian McDonald, owner &mdash; per The Herald-Palladium</cite></div>
    <p><a class="btn btn-ghost" href="/story">Read the full story</a></p>
  </div>
  <div>
    <h3>The back room is for the community</h3>
    <p class="note">The front half of the shop holds the chairs. The back is being outfitted as a lounge &mdash; and McDonald plans it as a meeting space for Narcotics Anonymous and Alcoholics Anonymous groups in the area, per his story in The Herald-Palladium.</p>
    <p class="note hoursline" style="margin-top:10px">Opening this week: {ADDR}, {CITY} &mdash; Monday&ndash;Friday 8am&ndash;7pm, Saturday 10am&ndash;4pm.</p>
  </div>
</div></section>

<section class="sect"><div class="wrap">
  <h2>Come see the shop</h2>
  <p class="lede">{ADDR}, {CITY} &mdash; downtown, in the Benton Harbor Arts District, two doors down from Sourdough House &amp; Coffee Bar. Opening this week. Or send the shop a note and we'll pass it along.</p>
  <p class="ctas" style="margin-bottom:18px"><a class="btn" href="/visit">Visit &amp; contact</a></p>
  {MAP}
</div></section>''',
    ldjson(SALON_LD) + ldjson(crumb(("/", "Home"))))

# ---------------- services hub ----------------
page("services.html", "/services",
    "Services — Lifted Hair Co., Benton Harbor MI",
    "Barbering, hair and beauty at Lifted Hair Co., 147 5th St in the Benton Harbor Arts District. Open Mon–Fri 8am–7pm, Sat 10am–4pm, closed Sunday.",
    f'''<section class="sect"><div class="wrap">
  <p class="kicker">Barbering &middot; Hair &middot; Beauty</p>
  <h1 style="font-size:2.4rem">Services</h1>
  <p class="lede">Lifted Hair Co. is a barbershop and salon at {ADDR} in the Benton Harbor Arts District. Three things happen in this shop: barbering, hair, and beauty &mdash; from barbers and hairstylists who take the chair time seriously.</p>
  <div class="cards3" style="margin-top:22px">
    <article class="card"><h3>Barbering</h3><p>The right hair cut or style, done by a licensed barber &mdash; owner Christian McDonald has been cutting hair in this community since 2011. Walk in for a cut; walk out with a lift.</p><p><a class="more" href="/barbering">Barbering details &rarr;</a></p></article>
    <article class="card"><h3>Hair</h3><p>Cuts and styles from hairstylists, in a shop built with high ceilings, broad windows, and chairs up front. The salon chairs are part of the point: people get love and care in the chair.</p><p><a class="more" href="/hair-beauty">Hair &amp; beauty details &rarr;</a></p></article>
    <article class="card"><h3>Beauty</h3><p>The beauty side of the shop &mdash; part of what makes Lifted a salon and barbershop at once, not one or the other.</p><p><a class="more" href="/hair-beauty">See what's inside &rarr;</a></p></article>
  </div>
  <p class="note" style="margin-top:20px">Prices are posted at the shop &mdash; ask at the chair. Hours: Monday&ndash;Friday 8am&ndash;7pm, Saturday 10am&ndash;4pm, closed Sunday.</p>
</div></section>

<section class="sect sect-alt"><div class="wrap split">
  <div>
    <h2>The lounge behind the chairs</h2>
    <p class="note">The front half of the shop holds the chairs. The back is ready to be outfitted as a lounge and seating area &mdash; and McDonald plans to use it as a meeting space for Narcotics Anonymous and Alcoholics Anonymous groups in the area.</p>
    <p class="note" style="margin-top:12px">&ldquo;Sitting in the salon chairs, people have an opportunity to receive love and care that might be in short supply in other parts of their life.&rdquo; &mdash; per The Herald-Palladium</p>
  </div>
  <div>
    <h3>A Broken Chain Company</h3>
    <p class="note">Lifted Hair Co. is a sister shop to Broken Chain Barbershop in Coloma &mdash; same owner, same culture, two towns. Broken Chain opened in 2023 and has kept operating while this Benton Harbor shop opens.</p>
    <p class="note" style="margin-top:12px"><a href="/story">Read how the two shops connect &rarr;</a></p>
  </div>
</div></section>''',
    ldjson(crumb(("/", "Home"), ("/services", "Services"))))

# ---------------- barbering detail ----------------
page("barbering.html", "/services",
    "Barbering — Lifted Hair Co., Benton Harbor MI",
    "Barbering at Lifted Hair Co., 147 5th St in the Benton Harbor Arts District — cuts and styles from a licensed barber since 2011. Mon–Fri 8am–7pm, Sat 10am–4pm.",
    f'''<section class="sect"><div class="wrap">
  <p class="kicker">Service &middot; Benton Harbor</p>
  <h1 style="font-size:2.4rem">Barbering in Benton Harbor</h1>
  <p class="lede">Lifted Hair Co. is a barbershop first &mdash; owned by Christian McDonald, a Benton Harbor native who has been a licensed barber since 2011. The shop opened in the Benton Harbor Arts District in December 2026 at {ADDR}, downtown.</p>
  <div class="cards3" style="margin-top:22px">
    <article class="card"><h3>The barber</h3><p>McDonald is a Benton Harbor native, licensed since 2011, and this is his second salon and barbershop &mdash; he also operates Broken Chain Barbershop in Coloma, open since 2023.</p></article>
    <article class="card"><h3>The chair</h3><p>&ldquo;Getting the right hair cut or style can boost confidence.&rdquo; That is the whole idea: a cut done well, in a shop where the culture is the point.</p></article>
    <article class="card"><h3>The culture</h3><p>&ldquo;The biggest thing that sets us apart is the culture we create.&rdquo; Lifted is built on recovery and community &mdash; the same spirit as its sister shop, Broken Chain.</p></article>
  </div>
  <div class="quote" style="margin-top:24px"><p>&ldquo;After I broke the chains of addiction, I lifted myself out of the struggle and that's what I wanted to dedicate this to. Lifting others out of that same struggle I was in.&rdquo;</p><cite>Christian McDonald, owner &mdash; per The Herald-Palladium</cite></div>
  <p class="note" style="margin-top:20px">Hours: Monday&ndash;Friday 8am&ndash;7pm, Saturday 10am&ndash;4pm, closed Sunday. Prices posted at the shop.</p>
  <p class="ctas" style="margin-top:16px"><a class="btn" href="/visit">Plan a visit</a> <a class="btn btn-ghost" href="/contact">Send a note</a></p>
</div></section>''',
    ldjson({"@context": "https://schema.org", "@type": "Service", "serviceType": "Barbering",
             "provider": SALON_LD, "areaServed": {"@type": "City", "name": "Benton Harbor",
             "containedInPlace": {"@type": "State", "name": "Michigan"}}})
    + ldjson(crumb(("/", "Home"), ("/services", "Services"), ("/barbering", "Barbering"))))

# ---------------- hair & beauty detail ----------------
page("hair-beauty.html", "/services",
    "Hair & Beauty — Lifted Hair Co., Benton Harbor MI",
    "Hair cuts, styles and beauty at Lifted Hair Co., 147 5th St in the Benton Harbor Arts District — a salon and barbershop under one roof. Mon–Fri 8am–7pm, Sat 10am–4pm.",
    f'''<section class="sect"><div class="wrap">
  <p class="kicker">Service &middot; Benton Harbor</p>
  <h1 style="font-size:2.4rem">Hair &amp; beauty in Benton Harbor</h1>
  <p class="lede">Lifted Hair Co. is a salon and barbershop at once &mdash; hair cuts and styles from barbers and hairstylists, plus the beauty side of the shop &mdash; at {ADDR} in the Benton Harbor Arts District.</p>
  <div class="cards3" style="margin-top:22px">
    <article class="card"><h3>The room</h3><p>The space has high ceilings and broad windows. The front half holds the chairs; the back is being outfitted as a lounge and seating area for the community.</p></article>
    <article class="card"><h3>The people</h3><p>Barbers and hairstylists who see the chair as more than a transaction &mdash; &ldquo;sitting in the salon chairs, people have an opportunity to receive love and care that might be in short supply in other parts of their life.&rdquo;</p></article>
    <article class="card"><h3>The family</h3><p>Lifted is &ldquo;a Broken Chain Company&rdquo; &mdash; a sister shop to Broken Chain Barbershop in Coloma, open since 2023 under the same ownership.</p></article>
  </div>
  <div class="quote" style="margin-top:24px"><p>&ldquo;We have such a unique opportunity to reach so many people on a given day. I wanted to use something I loved for the community.&rdquo;</p><cite>Christian McDonald, owner &mdash; per The Herald-Palladium</cite></div>
  <p class="note" style="margin-top:20px">Hours: Monday&ndash;Friday 8am&ndash;7pm, Saturday 10am&ndash;4pm, closed Sunday. Prices posted at the shop.</p>
  <p class="ctas" style="margin-top:16px"><a class="btn" href="/visit">Plan a visit</a> <a class="btn btn-ghost" href="/contact">Send a note</a></p>
</div></section>''',
    ldjson({"@context": "https://schema.org", "@type": "Service", "serviceType": "Hair and beauty services",
             "provider": SALON_LD, "areaServed": {"@type": "City", "name": "Benton Harbor",
             "containedInPlace": {"@type": "State", "name": "Michigan"}}})
    + ldjson(crumb(("/", "Home"), ("/services", "Services"), ("/hair-beauty", "Hair & Beauty"))))

# ---------------- story ----------------
page("story.html", "/story",
    "Our Story — Lifted Hair Co., Benton Harbor MI",
    "The story of Lifted Hair Co. — Christian McDonald, a Benton Harbor native and licensed barber since 2011, opening his second salon and barbershop in the Benton Harbor Arts District.",
    f'''<section class="sect"><div class="wrap" style="max-width:820px">
  <p class="kicker">Our story</p>
  <h1 style="font-size:2.4rem">Two names. One vision.</h1>
  <p class="lede">Lifted Hair Co. and Broken Chain Barbershop take their names from owner Christian McDonald's own experiences. Both shops are about lifting people up &mdash; one chair at a time.</p>
  <p style="margin:14px 0">McDonald is a Benton Harbor native and has been a licensed barber since 2011. He broke the chains of addiction, lifted himself out of the struggle, and dedicated his work to lifting others out of that same struggle. Broken Chain Barbershop opened in Coloma in 2023; Lifted Hair Co. is his second salon and barbershop, opening in December 2026 in the Benton Harbor Arts District at {ADDR}.</p>
  <div class="quote"><p>&ldquo;After I broke the chains of addiction, I lifted myself out of the struggle and that's what I wanted to dedicate this to. Lifting others out of that same struggle I was in.&rdquo;</p><cite>Christian McDonald &mdash; per The Herald-Palladium</cite></div>
  <h3 style="margin-top:26px">A shop with a back room for the neighborhood</h3>
  <p style="margin:10px 0">The front half of the shop holds the chairs. The back is being outfitted as a lounge and seating area &mdash; and McDonald plans it as a meeting space for Narcotics Anonymous and Alcoholics Anonymous groups in the area. &ldquo;I can have as many conversations as I want, but sometimes people need that structured source,&rdquo; he has said. The shop sits two doors down from Sourdough House &amp; Coffee Bar, in a district McDonald reached through a family friend's referral.</p>
  <h3 style="margin-top:26px">Built from the floors up</h3>
  <p style="margin:10px 0">&ldquo;We redid the floors, the walls, the ceilings,&rdquo; McDonald said of the build-out. &ldquo;Currently back there, they're doing the same thing. We had to do plumbing.&rdquo; The space has high ceilings and broad windows &mdash; and the culture, he says, is the point: &ldquo;The biggest thing that sets us apart is the culture we create.&rdquo;</p>
  <h3 style="margin-top:26px">The family</h3>
  <p style="margin:10px 0">Lifted Hair Co. is &ldquo;a Broken Chain Company&rdquo; &mdash; Broken Chain Barbershop in Coloma keeps operating under the same ownership, now with a second shop in downtown Benton Harbor. Follow the shops on Instagram at <a href="{IG}">{IG_HANDLE}</a> or find the Facebook page, Lifted Hair Co.</p>
  <p class="note" style="margin-top:24px">Sources: The Herald-Palladium, &ldquo;McDonald works to uplift community with new Benton Harbor barbershop&rdquo; (December 11, 2026); shop Instagram bio.</p>
</div></section>''',
    ldjson(crumb(("/", "Home"), ("/story", "Our Story"))))

# ---------------- visit ----------------
page("visit.html", "/visit",
    "Visit — Lifted Hair Co., Benton Harbor MI",
    "Visit Lifted Hair Co. at 147 5th St, Benton Harbor MI 49022 — downtown in the Benton Harbor Arts District. Mon–Fri 8am–7pm, Sat 10am–4pm, closed Sunday.",
    f'''<section class="sect"><div class="wrap split">
  <div>
    <p class="kicker">Visit</p>
    <h1 style="font-size:2.4rem">147 5th Street, downtown</h1>
    <p class="lede">Lifted Hair Co. is at {ADDR}, {CITY}, {REGION} {ZIP} &mdash; downtown, in the Benton Harbor Arts District, two doors down from Sourdough House &amp; Coffee Bar.</p>
    <h3 style="margin-top:20px">Hours</h3>
    <p class="note">Monday&ndash;Friday: 8am&ndash;7pm<br>Saturday: 10am&ndash;4pm<br>Sunday: closed</p>
    <p class="note" style="margin-top:14px">Opening this week in the Arts District &mdash; signs going up now.</p>
    <p class="ctas" style="margin-top:16px"><a class="btn" href="/contact">Send a note</a> <a class="btn btn-ghost" href="/services">See services</a></p>
  </div>
  <div>
    <h3>The shop</h3>
    <p class="note"><b>Lifted Hair Co.</b><br>{ADDR}<br>{CITY}, {REGION} {ZIP}</p>
    <p class="note" style="margin-top:12px">Barbershop &amp; salon &mdash; barbering, hair and beauty. A Broken Chain Company, sister shop to Broken Chain Barbershop in Coloma.</p>
    <p class="note" style="margin-top:12px"><a href="{IG}">Instagram {IG_HANDLE}</a> &middot; Facebook page: Lifted Hair Co.</p>
  </div>
</div></section>
<section class="sect sect-alt"><div class="wrap">
  <h2>Find the shop</h2>
  {MAP}
</div></section>''',
    ldjson(crumb(("/", "Home"), ("/visit", "Visit"))))

# ---------------- contact ----------------
page("contact.html", "/contact",
    "Contact — Lifted Hair Co., Benton Harbor MI",
    "Send Lifted Hair Co. a note — questions about barbering, hair or beauty at 147 5th St, Benton Harbor MI. Mon–Fri 8am–7pm, Sat 10am–4pm.",
    f'''<section class="sect"><div class="wrap split">
  <div>
    <h1 style="font-size:2rem">Send the shop a note</h1>
    <p class="lede">Questions about barbering, hair, beauty, or the lounge plans &mdash; the form below reaches Lifted Hair Co. You can also find the shop on Instagram at <a href="{IG}">{IG_HANDLE}</a>.</p>
    <form class="cform" method="post" action="/contact">
      <label for="name">Name</label>
      <input id="name" name="name" type="text" required maxlength="120">
      <label for="phone">Phone (optional)</label>
      <input id="phone" name="phone" type="tel" maxlength="60">
      <label for="email">Email</label>
      <input id="email" name="email" type="email" maxlength="120">
      <label for="message">Message</label>
      <textarea id="message" name="message" rows="6" required maxlength="4000"></textarea>
      <button class="btn" type="submit">Send it</button>
    </form>
    <p class="note" style="margin-top:14px">The shop is brand new and the chairs are busy &mdash; give us a little grace on replies.</p>
  </div>
  <div>
    <h3>The shop</h3>
    <p class="note"><b>Lifted Hair Co.</b><br>{ADDR}<br>{CITY}, {REGION} {ZIP}</p>
    <p class="note" style="margin-top:10px">Monday&ndash;Friday 8am&ndash;7pm<br>Saturday 10am&ndash;4pm<br>Sunday closed</p>
    <h3 style="margin-top:22px">On the site</h3>
    <p class="note"><a href="/visit">Hours &amp; map</a> &middot; <a href="/services">Services</a> &middot; <a href="/privacy">Privacy</a></p>
  </div>
</div></section>''',
    ldjson(crumb(("/", "Home"), ("/contact", "Contact"))))

# ---------------- privacy ----------------
page("privacy.html", "/contact",
    "Privacy — Lifted Hair Co., Benton Harbor MI",
    "How Lifted Hair Co. handles the information you send through this website.",
    f'''<section class="sect"><div class="wrap" style="max-width:760px">
  <h1 style="font-size:2rem">Privacy</h1>
  <p class="note" style="margin:14px 0"><a href="/contact">Contact form</a> &middot; <a href="/visit">visit</a> &middot; Instagram <a href="{IG}">{IG_HANDLE}</a></p>
  <p style="margin:10px 0">This is the Lifted Hair Co. website. The only personal information this site collects is what you choose to send through the contact form: your name, an optional phone number, your email address, and your message.</p>
  <h3 style="margin-top:20px">What we do with it</h3>
  <p style="margin:10px 0">Contact-form messages go to the shop so the team can reply to you. We don't sell your information, share it with advertisers, or use it for anything beyond answering you.</p>
  <h3 style="margin-top:20px">Cookies &amp; tracking</h3>
  <p style="margin:10px 0">This site sets no tracking cookies and runs no third-party ad scripts. The map is provided by Google; Google's own privacy terms apply to its embed.</p>
  <h3 style="margin-top:20px">Questions</h3>
  <p style="margin:10px 0">Write to us at {ADDR}, {CITY}, {REGION} {ZIP}, or use the <a href="/contact">contact form</a>.</p>
  <p class="note" style="margin-top:26px">Last updated: December 11, 2026.</p>
</div></section>''',
    ldjson(crumb(("/", "Home"), ("/privacy", "Privacy"))))

# ---------------- thanks ----------------
page("thanks.html", "/contact",
    "Thanks — Lifted Hair Co., Benton Harbor MI",
    "Your note is on its way to Lifted Hair Co. in downtown Benton Harbor.",
    '''<section class="sect"><div class="wrap" style="max-width:640px;text-align:center">
  <h1 style="font-size:2.2rem">Thanks &mdash; your note is on its way.</h1>
  <p class="lede" style="margin:14px auto">Lifted Hair Co. reads everything. The shop is brand new and the chairs are busy &mdash; give us a little grace on replies.</p>
  <p class="ctas" style="justify-content:center;margin-top:18px"><a class="btn" href="/">Back to the shop</a> <a class="btn btn-ghost" href="/services">See services</a></p>
</div></section>''',
    ldjson(crumb(("/", "Home"), ("/thanks", "Thanks"))))

# ---------------- 404 ----------------
page("404.html", "/",
    "Page not found — Lifted Hair Co., Benton Harbor MI",
    "That page isn't here — head back to Lifted Hair Co., the barbershop and salon at 147 5th St in the Benton Harbor Arts District.",
    '''<section class="sect"><div class="wrap" style="max-width:640px;text-align:center">
  <h1 style="font-size:2.2rem">404 &mdash; that page took a walk.</h1>
  <p class="lede" style="margin:14px auto">It isn't here. The shop, however, is: 147 5th St, downtown Benton Harbor, in the Arts District.</p>
  <p class="ctas" style="justify-content:center;margin-top:18px"><a class="btn" href="/">Back to the shop</a> <a class="btn btn-ghost" href="/visit">Visit</a></p>
</div></section>''',
    ldjson(crumb(("/", "Home"))))

print("done:", len(os.listdir(OUT)), "files in public/")