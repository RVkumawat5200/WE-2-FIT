#!/usr/bin/env python3
"""
V2 Fit website builder.
1) Edit the CONFIG below (domain, address, phone, city, etc.)
2) Run:  python3 build.py
All HTML pages, sitemap.xml and robots.txt are regenerated in /public.
Render runs this automatically on every deploy (see render.yaml).
"""
import json, os, shutil, datetime, html

# ======================= CONFIG — EDIT THIS =======================
CONFIG = {
    "name": "V2 Fit",
    "domain": "https://we-2-fit.onrender.com",   # change to your real domain (no trailing slash)
    "city": "Jaipur",                          # your city
    "area": "Chomu",                   # your locality / area
    "state": "Rajasthan",
    "pincode": "303702",
    "street": "",                                # optional: shop/plot no., road
    "phone": "+91 90790 95200",
    "whatsapp": "919079095200",
    "email": "rvkaistudio1000@gmail.com",
    "lat": "27.1660", "lng": "75.7240",
    "instagram": "",
    "facebook": "https://facebook.com/v2fit",
    "youtube": "https://youtube.com/@v2fit",
    "google_verification": "",
    "google_html_file": "googlede7a1c8db8d5613e.html",  # Search Console HTML-file verification   # paste Google Search Console HTML-tag code here (optional)
}
# ==================================================================

C = CONFIG
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "public")
TODAY = datetime.date.today().isoformat()
LOC = f"{C['area']}, {C['city']}"
ADDR_PREFIX = (html.escape(C["street"]) + ", ") if C["street"] else ""
U = "https://images.unsplash.com/"
IMG = {
    "hero":   U + "photo-1534438327276-14e5300c3a48?auto=format&fit=crop&w=1920&q=75",
    "floor":  U + "photo-1571902943202-507ec2618e8f?auto=format&fit=crop&w=1200&q=75",
    "weights":U + "photo-1583454110551-21f2fa2afe61?auto=format&fit=crop&w=1200&q=75",
    "cardio": U + "photo-1540497077202-7c8a3999166f?auto=format&fit=crop&w=1200&q=75",
    "yoga":   U + "photo-1544367567-0f2fcb009e0b?auto=format&fit=crop&w=1200&q=75",
    "box":    U + "photo-1549719386-74dfcbf7dbed?auto=format&fit=crop&w=1200&q=75",
    "hiit":   U + "photo-1517836357463-d25dfeac3438?auto=format&fit=crop&w=1200&q=75",
    "zumba":  U + "photo-1518611012118-696072aa579a?auto=format&fit=crop&w=1200&q=75",
    "cross":  U + "photo-1517963879433-6ad2b056d712?auto=format&fit=crop&w=1200&q=75",
    "t1":     U + "photo-1567013127542-490d757e51fc?auto=format&fit=crop&w=800&q=75",
    "t2":     U + "photo-1594381898411-846e7d193883?auto=format&fit=crop&w=800&q=75",
    "t3":     U + "photo-1571019614242-c5c5dee9f50b?auto=format&fit=crop&w=800&q=75",
    "t4":     U + "photo-1609899464926-c34737775d0d?auto=format&fit=crop&w=800&q=75",
    "g1":     U + "photo-1593079831268-3381b0db4a77?auto=format&fit=crop&w=900&q=75",
    "g2":     U + "photo-1574680096145-d05b474e2155?auto=format&fit=crop&w=900&q=75",
    "g3":     U + "photo-1581009146145-b5ef050c2e1e?auto=format&fit=crop&w=900&q=75",
    "g4":     U + "photo-1605296867304-46d5465a13f1?auto=format&fit=crop&w=900&q=75",
}

NAV = [("index.html","Home"),("about.html","About"),("classes.html","Classes"),
       ("schedule.html","Schedule"),("trainers.html","Trainers"),("membership.html","Membership"),
       ("gallery.html","Gallery"),("contact.html","Contact")]

def e(s): return html.escape(s, quote=True)

def url(page): return C["domain"] + ("/" if page == "index.html" else "/" + page)

def img(key, alt, cls="", eager=False):
    return (f'<img src="{IMG[key]}" alt="{e(alt)}" class="{cls}" '
            f'loading="{"eager" if eager else "lazy"}" decoding="async" width="1200" height="800" '
            f'onerror="this.onerror=null;this.classList.add(\'img-fallback\');this.removeAttribute(\'src\')">')

def business_schema():
    return {
        "@context": "https://schema.org", "@type": "HealthClub",
        "@id": C["domain"] + "/#gym", "name": C["name"], "url": C["domain"] + "/",
        "image": IMG["hero"], "logo": C["domain"] + "/assets/img/logo.svg",
        "telephone": C["phone"], "email": C["email"], "priceRange": "₹₹",
        "description": f"{C['name']} is a premium luxury gym in {LOC} offering personal training, strength, cardio, CrossFit, yoga, Zumba and boxing.",
        "address": {"@type": "PostalAddress", "streetAddress": C["street"] or C["area"], "addressLocality": C["city"],
                    "addressRegion": C["state"], "postalCode": C["pincode"], "addressCountry": "IN"},
        "geo": {"@type": "GeoCoordinates", "latitude": C["lat"], "longitude": C["lng"]},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"], "opens": "05:00", "closes": "23:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday", "opens": "07:00", "closes": "13:00"}],
        "sameAs": [x for x in (C["instagram"], C["facebook"], C["youtube"]) if x],
        "areaServed": [C["area"], C["city"]],
    }

def page(file, title, desc, keywords, body, extra_schema=None, h_class=""):
    canonical = url(file)
    schemas = [business_schema(), {
        "@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": C["domain"] + "/"}] +
            ([{"@type": "ListItem", "position": 2, "name": dict(NAV)[file], "item": canonical}] if file != "index.html" else [])}]
    if extra_schema: schemas.append(extra_schema)
    nav = "".join(f'<li><a href="{f}"{" class=\"active\" aria-current=\"page\"" if f == file else ""}>{n}</a></li>' for f, n in NAV)
    gv = f'<meta name="google-site-verification" content="{e(C["google_verification"])}">\n' if C["google_verification"] else ""
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="keywords" content="{e(keywords)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="author" content="{C['name']}">
<meta name="theme-color" content="#0b0b0d">
<meta name="geo.region" content="IN">
<meta name="geo.placename" content="{e(LOC)}">
<meta name="geo.position" content="{C['lat']};{C['lng']}">
<meta name="ICBM" content="{C['lat']}, {C['lng']}">
{gv}<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{C['name']}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{IMG['hero']}">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{IMG['hero']}">
<link rel="icon" href="assets/img/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://images.unsplash.com">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Outfit:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
{ld}
</head>
<body class="{h_class}">
<div class="loader" aria-hidden="true"><span>V2<em>FIT</em></span></div>
<a class="skip" href="#main">Skip to content</a>
<header class="header" id="top">
  <div class="container nav-wrap">
    <a href="index.html" class="logo" aria-label="{C['name']} home"><span>V2</span>FIT</a>
    <nav aria-label="Main navigation"><ul class="nav" id="nav">{nav}</ul></nav>
    <a href="contact.html#trial" class="btn btn-gold nav-cta">Free Trial</a>
    <button class="burger" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="footer">
  <div class="container footer-grid">
    <div>
      <a href="index.html" class="logo"><span>V2</span>FIT</a>
      <p class="muted">{C['name']} — the best luxury gym in {e(LOC)}. Premium equipment, certified trainers and results you can see.</p>
      <div class="socials">
        {"".join(f'<a href="{C[k]}" target="_blank" rel="noopener" aria-label="{n}">{a}</a>' for k,n,a in [("instagram","Instagram","IG"),("facebook","Facebook","FB"),("youtube","YouTube","YT")] if C[k])}
      </div>
    </div>
    <div><h3>Explore</h3><ul>{"".join(f'<li><a href="{f}">{n}</a></li>' for f, n in NAV)}</ul></div>
    <div><h3>Hours</h3><ul class="muted"><li>Mon – Sat: 5:00 AM – 11:00 PM</li><li>Sunday: 7:00 AM – 1:00 PM</li><li>Ladies batch: 11 AM – 4 PM</li></ul></div>
    <div><h3>Visit</h3>
      <address class="muted">{ADDR_PREFIX}{e(LOC)}, {e(C['state'])} {C['pincode']}<br>
      <a href="tel:{C['phone'].replace(' ','')}">{C['phone']}</a><br><a href="mailto:{C['email']}">{C['email']}</a></address></div>
  </div>
  <div class="container copy">© <span id="year">2026</span> {C['name']}. All rights reserved. · Best gym near me in {e(LOC)}</div>
</footer>
<a class="wa" href="https://wa.me/{C['whatsapp']}?text=Hi%20V2%20Fit%2C%20I%20want%20a%20free%20trial" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">
<svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .1-3.3-.8-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.4.6-.4.4c-.1.2-.3.3-.1.6.2.3.8 1.4 1.8 2.2 1.2 1.1 2.2 1.4 2.5 1.6.3.1.5.1.7-.1l.9-1.1c.2-.3.4-.2.7-.1l2 .9c.3.2.5.2.5.4.1.1.1.7-.1 1.3z"/></svg></a>
<button class="totop" id="totop" aria-label="Back to top">↑</button>
<script src="assets/js/main.js" defer></script>
</body>
</html>
"""

def hero_small(title, sub, key):
    return f"""<section class="page-hero"><div class="ph-bg">{img(key, f"{title} at {C['name']} gym in {LOC}", eager=True)}</div>
<div class="container ph-in reveal"><p class="eyebrow">{C['name']} · {e(LOC)}</p><h1>{title}</h1><p class="lead">{sub}</p>
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <span>{title}</span></nav></div></section>"""

CTA = f"""<section class="cta"><div class="container cta-in reveal"><h2>Your strongest self starts <em>today</em>.</h2>
<p>Claim a free 1-day pass at the best gym near you in {e(LOC)}.</p><a href="contact.html#trial" class="btn btn-gold">Book Free Trial</a></div></section>"""

CLASSES = [
 ("weights","Strength & Bodybuilding","Hammer Strength & Panatta machines, free weights up to 60 kg dumbbells, 6 power racks.","Muscle gain"),
 ("cardio","Cardio Zone","40+ Technogym treadmills, bikes, rowers and stair climbers with entertainment screens.","Fat loss"),
 ("cross","CrossFit & Functional","Olympic lifting platforms, rigs, sleds, kettlebells and battle ropes.","Athletic power"),
 ("hiit","HIIT Burn","45-minute high-intensity group sessions that torch up to 600 calories.","Fat loss"),
 ("yoga","Yoga & Mobility","Hatha, Vinyasa and Power Yoga in a calm, temperature-controlled studio.","Flexibility"),
 ("zumba","Zumba & Dance","High-energy Latin and Bollywood dance fitness — fun cardio for all levels.","Cardio fun"),
 ("box","Boxing & MMA","Bag work, pad drills and conditioning with certified combat coaches.","Self-defence"),
 ("floor","Personal Training","1-on-1 coaching with custom workout & Indian diet plans and monthly body scans.","Any goal"),
]
TRAINERS = [("t1","Vikram Singh","Head Coach · Strength","ACE certified, 12 yrs, national-level powerlifter."),
            ("t2","Ananya Rao","Yoga & Mobility Lead","RYT-500 yoga teacher, 8 yrs experience."),
            ("t3","Rohan Mehta","CrossFit & HIIT Coach","CrossFit L2, ex-state athlete, 7 yrs."),
            ("t4","Simran Kaur","Nutrition & Women's Fitness","K11 certified, sports nutritionist, 6 yrs.")]
PLANS = [("Monthly","2,499","month",["Full gym access","Locker & shower","1 fitness assessment","Group classes"],False),
         ("Quarterly","6,499","3 months",["Everything in Monthly","2 PT sessions","Diet plan","Body composition scan"],True),
         ("Half-Yearly","11,999","6 months",["Everything in Quarterly","4 PT sessions","Steam & sauna","Freeze up to 15 days"],False),
         ("Annual","19,999","year",["Everything in Half-Yearly","12 PT sessions","Monthly body scan","Guest passes ×6"],False)]
TIMES = ["06:00","07:00","08:00","17:00","18:00","19:00","20:00"]
DAYS = ["Mon","Tue","Wed","Thu","Fri","Sat"]
SCH = ["HIIT","Yoga","CrossFit","Zumba","Boxing","Strength"]
FAQS = [("Which is the best gym near me?", f"{C['name']} in {LOC} is rated among the best gyms in {C['city']} for its premium equipment, certified trainers and flexible timings from 5 AM to 11 PM."),
        ("What are the gym fees at V2 Fit?", "Memberships start at ₹2,499 per month. Quarterly, half-yearly and annual plans offer bigger savings plus personal training sessions."),
        ("Do you offer a free trial?", "Yes — every new visitor gets a free 1-day trial pass including a fitness assessment. Book it on our contact page or WhatsApp us."),
        ("Is there a separate ladies batch?", "Yes, a dedicated ladies-only batch runs every day from 11 AM to 4 PM with female trainers."),
        ("Do you provide personal trainers and diet plans?", "Yes, certified personal trainers create custom workout and Indian diet plans for weight loss, muscle gain and general fitness."),
        ("Is parking available?", "Yes, free two-wheeler and car parking is available for members.")]

def faq_schema():
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQS]}

def faq_html():
    return "".join(f'<details class="faq reveal"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in FAQS)

def class_cards(n=8):
    return "".join(f"""<article class="card reveal">{img(k, f"{t} at {C['name']} gym {LOC}")}
<div class="card-b"><span class="tag">{g}</span><h3>{t}</h3><p>{d}</p></div></article>""" for k,t,d,g in CLASSES[:n])

def trainer_cards():
    return "".join(f"""<article class="trainer reveal">{img(k, f"{n} - {r} at {C['name']} gym {C['city']}")}
<div class="trainer-b"><h3>{n}</h3><p class="gold">{r}</p><p>{d}</p></div></article>""" for k,n,r,d in TRAINERS)

def plan_cards():
    return "".join(f"""<article class="plan reveal{' featured' if f else ''}">{'<span class="badge">Most Popular</span>' if f else ''}
<h3>{n}</h3><p class="price">₹{p}<small>/{per}</small></p><ul>{"".join(f"<li>{x}</li>" for x in fs)}</ul>
<a href="contact.html?plan={n}#trial" class="btn {'btn-gold' if f else 'btn-line'}">Join {n}</a></article>""" for n,p,per,fs,f in PLANS)

def schedule_table():
    rows = ""
    for i,t in enumerate(TIMES):
        cells = "".join(f'<td data-label="{d}"><span class="cls" data-type="{SCH[(i+j)%len(SCH)]}">{SCH[(i+j)%len(SCH)]}</span></td>' for j,d in enumerate(DAYS))
        rows += f"<tr><th scope=\"row\">{t}</th>{cells}</tr>"
    head = "".join(f'<th scope="col">{d}</th>' for d in DAYS)
    filt = '<button class="chip active" data-filter="all">All</button>' + "".join(f'<button class="chip" data-filter="{s}">{s}</button>' for s in SCH)
    return f'<div class="filters" role="group" aria-label="Filter classes">{filt}</div><div class="table-wrap"><table class="sched"><caption class="sr">Weekly group class timetable at {C["name"]}</caption><thead><tr><th scope="col">Time</th>{head}</tr></thead><tbody>{rows}</tbody></table></div>'

MAP = f'<iframe class="map" title="{C["name"]} gym location map in {e(LOC)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q={C["lat"]},{C["lng"]}&z=15&output=embed"></iframe>'

KW_BASE = f"gym near me, best gym near me, gym in {C['city']}, gym in {C['area']}, best gym in {C['city']}, gym near {C['area']}, fitness center near me, V2 Fit, V2 Fit gym, luxury gym {C['city']}"

PAGES = {}

PAGES["index.html"] = dict(
 title=f"V2 Fit – Best Gym Near Me in {LOC} | Luxury Gym & Fitness Center",
 desc=f"V2 Fit is the best luxury gym near you in {LOC}. Personal training, weight loss, CrossFit, yoga, Zumba & boxing. Open 5 AM–11 PM. Book your free trial today!",
 kw=KW_BASE + f", gym near me with fees, unisex gym near me, gym for weight loss near me, 24 hour gym near me, gym membership {C['city']}",
 cls="home",
 body=f"""<section class="hero">
<div class="hero-bg">{img('hero', f"Luxury gym floor at V2 Fit, best gym in {LOC}", eager=True)}</div>
<div class="container hero-in">
<p class="eyebrow reveal">Premium Fitness Club · {e(LOC)}</p>
<h1 class="reveal">Train like an <em>icon</em>.<br>V2 Fit — the best gym near you.</h1>
<p class="lead reveal">Ultra-luxury equipment, elite certified coaches and a community that pushes you further. Welcome to {e(C['city'])}'s most premium gym.</p>
<div class="hero-cta reveal"><a href="contact.html#trial" class="btn btn-gold">Book Free Trial</a><a href="membership.html" class="btn btn-line">View Plans</a></div>
<div class="stats reveal">
<div><strong class="count" data-to="2500">0</strong><span>+ Members</span></div>
<div><strong class="count" data-to="18">0</strong><span>Expert Coaches</span></div>
<div><strong class="count" data-to="12000">0</strong><span>Sq.ft Floor</span></div>
<div><strong class="count" data-to="50">0</strong><span>+ Weekly Classes</span></div></div></div>
<a href="#why" class="scroll-down" aria-label="Scroll down"><span></span></a></section>

<section class="marquee" aria-hidden="true"><div class="track">STRENGTH ✦ CARDIO ✦ CROSSFIT ✦ YOGA ✦ ZUMBA ✦ BOXING ✦ PERSONAL TRAINING ✦ STEAM & SAUNA ✦ STRENGTH ✦ CARDIO ✦ CROSSFIT ✦ YOGA ✦ ZUMBA ✦ BOXING ✦ PERSONAL TRAINING ✦ STEAM & SAUNA ✦</div></section>

<section class="section" id="why"><div class="container split">
<div class="reveal">{img('floor', f"Premium strength training area inside V2 Fit gym {C['city']}", 'rounded')}</div>
<div class="reveal"><p class="eyebrow">Why V2 Fit</p><h2>Not just a gym. A <em>luxury</em> fitness experience.</h2>
<p>Looking for the best gym near me in {e(LOC)}? V2 Fit brings international-standard equipment, spotless hygiene and personal attention under one roof.</p>
<ul class="ticks"><li>Imported Technogym & Hammer Strength machines</li><li>Certified trainers with custom diet plans</li><li>Steam, sauna & premium locker rooms</li><li>Fully air-conditioned, 12,000 sq.ft floor</li><li>Separate ladies batch & free parking</li></ul>
<a href="about.html" class="btn btn-line">Discover Our Story</a></div></div></section>

<section class="section dark"><div class="container"><div class="head reveal"><p class="eyebrow">Programs</p><h2>Classes for every <em>goal</em></h2><p>From fat loss to muscle building — find your perfect workout at our gym in {e(C['city'])}.</p></div>
<div class="grid g4">{class_cards(4)}</div><div class="center"><a href="classes.html" class="btn btn-line">All Classes</a></div></div></section>

<section class="section"><div class="container"><div class="head reveal"><p class="eyebrow">Membership</p><h2>Gym fees & <em>plans</em></h2><p>Transparent pricing. No hidden charges. Zero admission fee this month.</p></div>
<div class="grid g4">{plan_cards()}</div></div></section>

<section class="section dark"><div class="container"><div class="head reveal"><p class="eyebrow">Coaches</p><h2>Meet the <em>elite</em> team</h2></div>
<div class="grid g4">{trainer_cards()}</div></div></section>

<section class="section"><div class="container"><div class="head reveal"><p class="eyebrow">Reviews</p><h2>What members <em>say</em></h2></div>
<div class="slider reveal" id="slider" aria-live="polite">
<blockquote class="slide active"><p>“Best gym near me, hands down. Lost 14 kg in 5 months with Vikram sir's plan.”</p><cite>— Arjun P., member since 2024</cite></blockquote>
<blockquote class="slide"><p>“Feels like a 5-star hotel. Spotless, never crowded and the ladies batch is amazing.”</p><cite>— Neha S., member since 2025</cite></blockquote>
<blockquote class="slide"><p>“The CrossFit coaching here is world class. Totally worth every rupee.”</p><cite>— Karan M., member since 2023</cite></blockquote>
<div class="dots"><button aria-label="Review 1" class="active"></button><button aria-label="Review 2"></button><button aria-label="Review 3"></button></div></div></div></section>

<section class="section dark"><div class="container narrow"><div class="head reveal"><p class="eyebrow">FAQ</p><h2>Questions? <em>Answered.</em></h2></div>{faq_html()}</div></section>
{CTA}""", schema=faq_schema())

PAGES["about.html"] = dict(
 title=f"About V2 Fit | Premium Gym & Fitness Club in {LOC}",
 desc=f"Learn about V2 Fit, a luxury gym in {LOC} built for real results. Our story, mission, world-class facilities and amenities — the top-rated gym near you.",
 kw=KW_BASE + f", about V2 Fit, premium gym {C['city']}, gym with steam and sauna near me, AC gym near me",
 body=hero_small("About V2 Fit", f"Built in {e(C['city'])} with one goal — to make world-class fitness feel personal.", "floor") + f"""
<section class="section"><div class="container split">
<div class="reveal"><p class="eyebrow">Our Story</p><h2>From one passion to {e(C['city'])}'s <em>most loved</em> gym</h2>
<p>V2 Fit was founded by athletes who were tired of crowded, outdated gyms. We set out to build a space that feels like a luxury club — with the coaching quality of a pro sports facility.</p>
<p>Today, 2,500+ members in {e(LOC)} trust us for weight loss, muscle building, sports conditioning and overall wellness.</p></div>
<div class="reveal">{img('weights', f"Free weights section at V2 Fit gym {LOC}", 'rounded')}</div></div></section>
<section class="section dark"><div class="container"><div class="head reveal"><p class="eyebrow">Facilities</p><h2>World-class <em>amenities</em></h2></div>
<div class="grid g3 feats">
{"".join(f'<div class="feat reveal"><span class="ico">{i}</span><h3>{t}</h3><p>{d}</p></div>' for i,t,d in [("◆","Imported Equipment","Technogym, Hammer Strength, Panatta & Life Fitness."),("❄","Fully Air-Conditioned","Climate-controlled floor with fresh-air circulation."),("♨","Steam & Sauna","Recover faster in our premium spa zone."),("⚿","Smart Lockers","Secure digital lockers with luxury showers."),("☕","Protein Bar","Shakes, supplements & healthy snacks."),("P","Free Parking","Ample car and bike parking for members.")])}
</div></div></section>
<section class="section"><div class="container grid g3">
<div class="feat reveal"><h3>Mission</h3><p>Deliver results-driven, science-backed fitness to every member.</p></div>
<div class="feat reveal"><h3>Vision</h3><p>To be the No. 1 premium gym in {e(C['city'])} and beyond.</p></div>
<div class="feat reveal"><h3>Values</h3><p>Discipline, hygiene, respect and relentless progress.</p></div></div></section>{CTA}""")

PAGES["classes.html"] = dict(
 title=f"Gym Classes in {C['city']} – CrossFit, Yoga, Zumba, HIIT | V2 Fit",
 desc=f"Explore group fitness classes near you at V2 Fit {LOC}: strength training, CrossFit, HIIT, yoga, Zumba, boxing & personal training for all levels.",
 kw=KW_BASE + f", zumba classes near me, yoga classes near me, crossfit near me, boxing classes near me, personal trainer near me, HIIT classes {C['city']}",
 body=hero_small("Classes & Programs", "Eight signature programs. One goal — the best version of you.", "cross") + f"""
<section class="section"><div class="container"><div class="grid g4">{class_cards()}</div>
<div class="center"><a href="schedule.html" class="btn btn-gold">See Class Timings</a></div></div></section>{CTA}""",
 schema={"@context":"https://schema.org","@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"name":c[1]} for i,c in enumerate(CLASSES)]})

PAGES["schedule.html"] = dict(
 title=f"Gym Timings & Class Schedule | V2 Fit {LOC}",
 desc=f"V2 Fit gym timings: Mon–Sat 5 AM–11 PM, Sunday 7 AM–1 PM. View the weekly class schedule for HIIT, yoga, CrossFit, Zumba & boxing in {LOC}.",
 kw=KW_BASE + f", gym timings near me, gym open now near me, morning gym near me, evening gym batch {C['city']}, ladies gym timing near me",
 body=hero_small("Timings & Schedule", "Early bird or night owl — we've got a slot for you.", "hiit") + f"""
<section class="section"><div class="container">
<div class="grid g3 hours">
<div class="feat reveal"><h3>Mon – Sat</h3><p class="big">5:00 AM – 11:00 PM</p></div>
<div class="feat reveal"><h3>Sunday</h3><p class="big">7:00 AM – 1:00 PM</p></div>
<div class="feat reveal"><h3>Ladies Batch</h3><p class="big">11:00 AM – 4:00 PM</p></div></div>
<p class="status reveal" id="openStatus" aria-live="polite"></p>
<div class="head reveal"><p class="eyebrow">Weekly Timetable</p><h2>Group class <em>schedule</em></h2><p>Tap a class to filter.</p></div>
{schedule_table()}</div></section>{CTA}""")

PAGES["trainers.html"] = dict(
 title=f"Certified Personal Trainers in {C['city']} | V2 Fit Coaches",
 desc=f"Meet V2 Fit's certified personal trainers in {LOC}. Expert coaches for weight loss, bodybuilding, CrossFit, yoga and nutrition — find a personal trainer near you.",
 kw=KW_BASE + f", personal trainer near me, fitness trainer {C['city']}, female trainer near me, gym trainer near me",
 body=hero_small("Our Trainers", "Certified. Experienced. Obsessed with your results.", "t3") + f"""
<section class="section"><div class="container"><div class="grid g4">{trainer_cards()}</div></div></section>{CTA}""")

PAGES["membership.html"] = dict(
 title=f"Gym Membership Fees & Plans in {C['city']} | V2 Fit",
 desc=f"Affordable luxury gym membership in {LOC}. Monthly from ₹2,499, quarterly, half-yearly and annual plans with personal training. Compare V2 Fit gym fees.",
 kw=KW_BASE + f", gym fees near me, gym membership price {C['city']}, cheap gym near me, monthly gym fees, gym packages near me",
 body=hero_small("Membership Plans", "Premium fitness. Honest pricing. No admission fee this month.", "weights") + f"""
<section class="section"><div class="container"><div class="grid g4">{plan_cards()}</div>
<p class="note reveal">All prices include GST. Student & couple discounts available — ask at the front desk.</p></div></section>
<section class="section dark"><div class="container narrow"><div class="head reveal"><h2>Membership <em>FAQ</em></h2></div>{faq_html()}</div></section>{CTA}""",
 schema=faq_schema())

PAGES["gallery.html"] = dict(
 title=f"Gym Photos & Gallery | V2 Fit Luxury Gym {LOC}",
 desc=f"See inside V2 Fit — photos of our luxury gym floor, equipment, cardio zone, yoga studio and classes in {LOC}. The best-looking gym near you.",
 kw=KW_BASE + f", gym photos, gym interior {C['city']}, V2 Fit photos",
 body=hero_small("Gallery", "Step inside the most premium gym in town.", "g1") + f"""
<section class="section"><div class="container"><div class="gallery">
{"".join(f'<button class="g-item reveal" data-full="{IMG[k]}" aria-label="Open photo: {e(a)}">{img(k, a)}</button>' for k,a in [("g1",f"Dumbbell rack at V2 Fit gym {C['city']}"),("g2","Member doing battle ropes workout"),("g3","Strength training at V2 Fit"),("g4","Group workout class at V2 Fit"),("cardio","Cardio zone treadmills"),("yoga","Yoga studio session"),("box","Boxing training area"),("zumba","Zumba dance fitness class"),("hiit","HIIT functional training")])}
</div></div></section>
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Photo viewer" hidden><button class="lb-close" aria-label="Close">×</button><img src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" alt=""></div>{CTA}""")

PAGES["contact.html"] = dict(
 title=f"Contact V2 Fit | Gym Address, Location & Free Trial – {LOC}",
 desc=f"Visit V2 Fit in {LOC}. Call {C['phone']}, WhatsApp us or book a free gym trial online. Get directions to the best gym near you.",
 kw=KW_BASE + f", gym address {C['area']}, gym contact number, gym location {C['city']}, free gym trial near me",
 body=hero_small("Contact & Location", "Your free trial is one message away.", "box") + f"""
<section class="section" id="trial"><div class="container split">
<div class="reveal"><p class="eyebrow">Free Trial</p><h2>Book your <em>free</em> pass</h2>
<form class="form" id="trialForm" novalidate>
<div class="row"><label>Full Name<input name="name" required minlength="2" autocomplete="name"></label>
<label>Phone<input name="phone" type="tel" required pattern="[0-9+ ]{{10,15}}" autocomplete="tel"></label></div>
<label>Email<input name="email" type="email" autocomplete="email"></label>
<label>Interested In<select name="plan" id="planSelect"><option>Free Trial</option>{"".join(f"<option>{p[0]}</option>" for p in PLANS)}<option>Personal Training</option></select></label>
<label>Preferred Time<select name="time"><option>Morning (5–10 AM)</option><option>Afternoon (11 AM–4 PM)</option><option>Evening (5–11 PM)</option></select></label>
<label>Message<textarea name="msg" rows="3"></textarea></label>
<button class="btn btn-gold" type="submit">Send via WhatsApp</button>
<p class="form-msg" id="formMsg" role="status"></p></form></div>
<div class="reveal"><div class="info">
<h3>Address</h3><p>{ADDR_PREFIX}{e(LOC)}, {e(C['state'])} {C['pincode']}</p>
<h3>Phone</h3><p><a href="tel:{C['phone'].replace(' ','')}">{C['phone']}</a></p>
<h3>Email</h3><p><a href="mailto:{C['email']}">{C['email']}</a></p>
<h3>Hours</h3><p>Mon–Sat 5 AM – 11 PM · Sun 7 AM – 1 PM</p>
<a class="btn btn-line" target="_blank" rel="noopener" href="https://www.google.com/maps/dir/?api=1&destination={C['lat']},{C['lng']}">Get Directions</a></div>
{MAP}</div></div></section>""")

def main():
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"))
    for f, p in PAGES.items():
        with open(os.path.join(OUT, f), "w", encoding="utf-8") as fh:
            fh.write(page(f, p["title"], p["desc"], p["kw"], p["body"], p.get("schema"), p.get("cls", "")))
    nf = page("index.html", f"Page Not Found | {C['name']}", "The page you are looking for does not exist.", KW_BASE,
              '<section class="page-hero nf"><div class="container ph-in"><h1>404</h1><p class="lead">This page skipped leg day. Let\'s get you back.</p><a href="index.html" class="btn btn-gold">Go Home</a></div></section>')
    nf = nf.replace('content="index, follow, max-image-preview:large"', 'content="noindex, follow"').replace('href="', 'href="/').replace('src="assets', 'src="/assets')
    nf = nf.replace('href="/https', 'href="https').replace('href="/tel', 'href="tel').replace('href="/mailto', 'href="mailto').replace('href="/#', 'href="#')
    with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as fh: fh.write(nf)
    pri = {"index.html": "1.0", "membership.html": "0.9", "contact.html": "0.9", "classes.html": "0.8", "schedule.html": "0.8"}
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for f in PAGES:
        sm += f"  <url><loc>{url(f)}</loc><lastmod>{TODAY}</lastmod><changefreq>weekly</changefreq><priority>{pri.get(f,'0.7')}</priority></url>\n"
    sm += "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /404.html\n\nSitemap: {C['domain']}/sitemap.xml\n")
    open(os.path.join(OUT, "site.webmanifest"), "w").write(json.dumps({"name": C["name"], "short_name": "V2 Fit", "start_url": "/", "display": "standalone", "background_color": "#0b0b0d", "theme_color": "#0b0b0d", "icons": [{"src": "/assets/img/logo.svg", "sizes": "any", "type": "image/svg+xml"}]}))
    if C.get("google_html_file"):
        open(os.path.join(OUT, C["google_html_file"]), "w").write(f"google-site-verification: {C['google_html_file']}")
    print(f"Built {len(PAGES)} pages + 404, sitemap.xml, robots.txt -> {OUT}")

if __name__ == "__main__":
    main()
