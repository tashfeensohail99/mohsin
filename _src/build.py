# -*- coding: utf-8 -*-
"""Static site generator — DAAC Festify Culture Works Canada (daacfestify.ca).
Run: python build.py  -> writes HTML into ../site/"""
import os

SITE = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "site"))
BASE = "https://www.daacfestify.ca"

LEGAL = "DAAC FESTIFY CULTURE WORKS CANADA LTD."
ADDR = "448 Gibraltar Drive, Unit 9, Mississauga, Ontario L5T 2N8, Canada"
CORP = "Ontario Corporation No. 1001542523"
MAIL, TEL = "admin@daacfestify.ca", "+1 (905) 000-0000"

NAV = [("index.html", "Home"), ("about.html", "About"), ("services.html", "Services"),
       ("festivals.html", "Festivals"), ("impact.html", "Impact"),
       ("partners.html", "Partners"), ("media.html", "Media"), ("contact.html", "Contact")]

# ----------------------------------------------------------------- svg art
PETAL8 = ('<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path fill="{c}" '
          'd="M12 2l2.1 7.9L22 12l-7.9 2.1L12 22l-2.1-7.9L2 12l7.9-2.1z"/></svg>')

def ic(body, vb="0 0 56 56"):
    return f'<svg class="icon" viewBox="{vb}" fill="none" aria-hidden="true">{body}</svg>'

IC_PLAN = ic('<circle cx="28" cy="28" r="24" stroke="#C9972C" stroke-width="2"/>'
             '<path d="M28 8c3 6.5 3 13.5 0 20-3-6.5-3-13.5 0-20Z" fill="#7E1F2E"/>'
             '<path d="M28 48c-3-6.5-3-13.5 0-20 3 6.5 3 13.5 0 20Z" fill="#7E1F2E"/>'
             '<path d="M8 28c6.5-3 13.5-3 20 0-6.5 3-13.5 3-20 0Z" fill="#C8102E"/>'
             '<path d="M48 28c-6.5 3-13.5 3-20 0 6.5-3 13.5-3 20 0Z" fill="#C8102E"/>'
             '<circle cx="28" cy="28" r="4.5" fill="#14233A"/>')
IC_PROD = ic('<path d="M6 30a22 22 0 0 1 44 0" stroke="#C9972C" stroke-width="2.5"/>'
             '<rect x="14" y="30" width="5" height="18" rx="2" fill="#14233A"/>'
             '<rect x="25.5" y="26" width="5" height="22" rx="2" fill="#7E1F2E"/>'
             '<rect x="37" y="30" width="5" height="18" rx="2" fill="#14233A"/>'
             '<circle cx="28" cy="12" r="3" fill="#C8102E"/>')
IC_TALENT = ic('<path d="M28 46C24 32 16 24 8 22c10-4 18-2 24 6" fill="#C9972C"/>'
               '<path d="M28 46c0-15 5-25 14-30-1 11-5 21-10 27" fill="#7E1F2E"/>'
               '<path d="M28 46c-2-13 1-24 9-32 1 12-2 23-7 30" fill="#C8102E" opacity=".88"/>'
               '<circle cx="28" cy="49" r="3.4" fill="#14233A"/>')
IC_SPONSOR = ic('<circle cx="21" cy="28" r="13" stroke="#7E1F2E" stroke-width="3"/>'
                '<circle cx="35" cy="28" r="13" stroke="#C9972C" stroke-width="3"/>'
                '<circle cx="28" cy="28" r="3.6" fill="#14233A"/>')
IC_MKT = ic('<circle cx="16" cy="28" r="4.5" fill="#7E1F2E"/>'
            '<path d="M25 16a17 17 0 0 1 0 24" stroke="#C8102E" stroke-width="3" stroke-linecap="round"/>'
            '<path d="M32 10a26 26 0 0 1 0 36" stroke="#C9972C" stroke-width="3" stroke-linecap="round"/>'
            '<path d="M39 4a35 35 0 0 1 0 48" stroke="#14233A" stroke-width="3" stroke-linecap="round" opacity=".85"/>')
ICONS = [IC_PLAN, IC_PROD, IC_TALENT, IC_SPONSOR, IC_MKT]

GL_CREATE = '<svg class="glyph" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 4c2.4 5.6 2.4 11.2 0 16.8C17.6 15.2 17.6 9.6 20 4Z" fill="#C8102E"/><path d="M33 11c-1.5 6-5 10.4-10.4 13.2 1.5-6 5-10.4 10.4-13.2Z" fill="#C9972C"/><path d="M7 11c5.4 2.8 8.9 7.2 10.4 13.2C12 21.4 8.5 17 7 11Z" fill="#7E1F2E"/><circle cx="20" cy="30" r="4" fill="#14233A"/></svg>'
GL_INCL = '<svg class="glyph" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="9" r="4" fill="#7E1F2E"/><circle cx="30" cy="14.5" r="4" fill="#C9972C"/><circle cx="30" cy="25.5" r="4" fill="#C8102E"/><circle cx="20" cy="31" r="4" fill="#14233A"/><circle cx="10" cy="25.5" r="4" fill="#C9972C"/><circle cx="10" cy="14.5" r="4" fill="#C8102E"/></svg>'
GL_INTEG = '<svg class="glyph" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="16" stroke="#C9972C" stroke-width="2.5" fill="none"/><path d="M20 11l1.6 3 3-1.6-.6 3.2 3.3-.3-2 2.7 2.3 1.9-3.4.6.7 2.7-3.3-1.6-.5.4v4h-2.2v-4l-.5-.4-3.3 1.6.7-2.7-3.4-.6 2.3-1.9-2-2.7 3.3.3-.6-3.2 3 1.6z" fill="#7E1F2E"/></svg>'
GL_COLLAB = '<svg class="glyph" viewBox="0 0 40 40" aria-hidden="true"><path d="M14 32C12 22 14 13 22 6c1 10-1 19-8 26Z" fill="#7E1F2E" opacity=".9"/><path d="M26 32C28 22 26 13 18 6c-1 10 1 19 8 26Z" fill="#C9972C" opacity=".85"/></svg>'
GL_SUST = '<svg class="glyph" viewBox="0 0 40 40" aria-hidden="true"><path d="M8 32C8 18 18 8 33 7c-2 15-12 25-25 25Z" fill="#3B6D11" opacity=".85"/><path d="M8 32c6-8 14-13 25-15" stroke="#FBF6EE" stroke-width="1.6" fill="none"/></svg>'

POSTER_A = """<svg viewBox="0 0 640 360" role="img" aria-label="Brand artwork for the Ontario Multicultural Festival">
<rect width="640" height="360" fill="#14233A"/>
<g opacity=".5" stroke="#C9972C" stroke-width="1">{rays}</g>
<g transform="translate(320 372)">{petals}</g>
<g>{bunting}</g>
<circle cx="320" cy="372" r="56" fill="#FBF6EE"/><circle cx="320" cy="372" r="56" fill="none" stroke="#C9972C" stroke-width="2"/>
</svg>"""
_rays = "".join(f'<line x1="320" y1="372" x2="{320 + 700 * __import__("math").cos(__import__("math").radians(a)):.0f}" y2="{372 + 700 * __import__("math").sin(__import__("math").radians(a)):.0f}"/>' for a in range(190, 351, 16))
_petA = "".join(f'<g transform="rotate({a})"><path d="M0 0C26 -38 24.5 -101 0 -143C-24.5 -101 -26 -38 0 0Z" fill="{c}" opacity=".94"/></g>'
                for a, c in [(-64, "#C9972C"), (-32, "#C8102E"), (0, "#7E1F2E"), (32, "#C8102E"), (64, "#C9972C")])
_bunt = '<path d="M0 0 L640 0 L640 6 L0 6Z" fill="#C9972C"/>' + "".join(
    f'<path d="M{x} 6 L{x+20} 34 L{x+40} 6Z" fill="{c}"/>' for x, c in
    [(20, "#C8102E"), (80, "#FBF6EE"), (140, "#C9972C"), (200, "#C8102E"), (260, "#FBF6EE"),
     (320, "#C9972C"), (380, "#C8102E"), (440, "#FBF6EE"), (500, "#C9972C"), (560, "#C8102E")])
POSTER_A = POSTER_A.format(rays=_rays, petals=_petA, bunting=_bunt)

POSTER_B = ('<svg viewBox="0 0 640 360" role="img" aria-label="Brand artwork for the Heritage and Harvest Festival">'
            '<rect width="640" height="360" fill="#7E1F2E"/>'
            + "".join(f'<circle cx="{(i*53)%640}" cy="{(i*97)%330+12}" r="{3+(i%3)}" fill="#FBF6EE" opacity=".55"/>' for i in range(26))
            + "".join(f'<g transform="translate({40+i*80} 372)"><path d="M0 0C11 -22 11 -62 0 -88C-11 -62 -11 -22 0 0Z" fill="#C9972C" opacity=".{88 if i%2 else 72}"/></g>' for i in range(8))
            + '<g transform="translate(560 64)" opacity=".35">'
            + "".join(f'<g transform="rotate({a})"><path d="M0 0C7 -11 7 -30 0 -44C-7 -30 -7 -11 0 0Z" fill="#FBF6EE"/></g>' for a in range(0, 360, 45))
            + '</g></svg>')

TILES = [
    '<svg viewBox="0 0 200 200" aria-hidden="true"><rect width="200" height="200" fill="#14233A"/><g transform="translate(100 210)">' + "".join(f'<g transform="rotate({a})"><path d="M0 0C20 -30 19 -78 0 -110C-19 -78 -20 -30 0 0Z" fill="{c}"/></g>' for a, c in [(-52, "#C9972C"), (-26, "#C8102E"), (0, "#7E1F2E"), (26, "#C8102E"), (52, "#C9972C")]) + '<circle r="34" fill="#14233A" stroke="#C9972C" stroke-width="2"/></g></svg>',
    '<svg viewBox="0 0 200 200" aria-hidden="true"><rect width="200" height="200" fill="#FBF6EE"/>' + "".join(f'<g transform="translate({x} {y}) rotate(45)"><path d="M0 0C9 -14 9 -38 0 -54C-9 -38 -9 -14 0 0Z" fill="{c}"/></g>' for x, y, c in [(40, 90, "#7E1F2E"), (90, 140, "#C9972C"), (140, 190, "#7E1F2E"), (90, 40, "#C8102E"), (140, 90, "#C9972C"), (190, 140, "#C8102E"), (190, 40, "#7E1F2E")]) + '</svg>',
    '<svg viewBox="0 0 200 200" aria-hidden="true"><rect width="200" height="200" fill="#F4ECDF"/>' + "".join(f'<circle cx="{(i*47)%190+8}" cy="{(i*83)%190+6}" r="{4+(i%4)}" fill="{["#14233A","#7E1F2E","#C9972C","#C8102E"][i%4]}"/>' for i in range(22)) + '</svg>',
    '<svg viewBox="0 0 200 200" aria-hidden="true"><rect width="200" height="200" fill="#C9972C"/>' + "".join(('<path d="M0 {y0} L200 {y0} L200 {y1} L0 {y1}Z" fill="#B8861F"/>'.format(y0=y, y1=y + 3)) for y in (46, 106, 166)) + "".join(f'<path d="M{x} {y} L{x+16} {y+24} L{x+32} {y}Z" fill="{c}"/>' for y in (49, 109, 169) for x, c in [(12, "#14233A"), (60, "#FBF6EE"), (108, "#7E1F2E"), (156, "#FBF6EE")]) + '</svg>',
    '<svg viewBox="0 0 200 200" aria-hidden="true"><rect width="200" height="200" fill="#7E1F2E"/>' + "".join(f'<circle cx="100" cy="100" r="{r}" fill="none" stroke="{"#C9972C" if i%2 else "#FBF6EE"}" stroke-width="{6-i}" opacity=".{95-i*9}"/>' for i, r in enumerate((18, 38, 58, 78, 98))) + '</svg>',
    '<svg viewBox="0 0 200 200" aria-hidden="true"><rect width="200" height="200" fill="#FBF6EE"/>' + "".join(f'<g transform="translate({x} {y}) scale(1.35)"><path fill="{c}" d="M0 -7.8 L1.7 -4.6 L4.9 -6.3 L4.2 -2.9 L7.8 -3.2 L5.7 -0.3 L8.1 1.7 L4.4 2.4 L5.1 5.3 L1.6 3.6 L1.05 4 L1.05 8.4 L-1.05 8.4 L-1.05 4 L-1.6 3.6 L-5.1 5.3 L-4.4 2.4 L-8.1 1.7 L-5.7 -0.3 L-7.8 -3.2 L-4.2 -2.9 L-4.9 -6.3 L-1.7 -4.6 Z"/></g>' for i, (x, y, c) in enumerate([(33, 33, "#C8102E"), (100, 33, "#14233A"), (167, 33, "#C8102E"), (66, 100, "#7E1F2E"), (133, 100, "#C9972C"), (33, 167, "#14233A"), (100, 167, "#C8102E"), (167, 167, "#7E1F2E")])) + '</svg>',
]

CHECK = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path fill="#C9972C" d="M12 2l2.1 7.9L22 12l-7.9 2.1L12 22l-2.1-7.9L2 12l7.9-2.1z"/></svg>'

# ----------------------------------------------------------------- chrome
def head(title, desc, path):
    return f"""<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}/{'' if path == 'index.html' else path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="DAAC Festify">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}/{'' if path == 'index.html' else path}">
<meta property="og:image" content="{BASE}/assets/img/og-image.png">
<meta property="og:locale" content="en_CA">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#14233A">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="alternate icon" href="assets/img/favicon.ico">
<link rel="apple-touch-icon" href="assets/img/icon-512.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preload" href="assets/fonts/Manrope-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/PlayfairDisplay-Bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/main.css">
<script type="application/ld+json">{{
  "@context":"https://schema.org","@type":"Organization","name":"DAAC Festify",
  "legalName":"{LEGAL}","foundingDate":"2026-03-19",
  "founder":{{"@type":"Person","name":"Mohsin Hassan Khan","jobTitle":"Founder & CEO"}},
  "address":{{"@type":"PostalAddress","streetAddress":"448 Gibraltar Drive, Unit 9",
  "addressLocality":"Mississauga","addressRegion":"ON","postalCode":"L5T 2N8","addressCountry":"CA"}},
  "url":"{BASE}","email":"{MAIL}","logo":"{BASE}/assets/img/icon-512.png",
  "description":"Multicultural festival production and event management company incorporated in Ontario, Canada."}}</script>
</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>
<div class="topbar"><div class="container">
  <span><span class="leaf">&#127809;</span>&nbsp; Incorporated in Ontario, Canada &nbsp;&middot;&nbsp; {CORP}</span>
  <span class="hide-m">Mississauga, Ontario &nbsp;&middot;&nbsp; <a href="mailto:{MAIL}">{MAIL}</a></span>
</div></div>
<div class="nav-wrap"><nav class="nav" aria-label="Main navigation">
  <a class="brand" href="index.html"><img src="assets/img/lockup-horizontal.svg" alt="DAAC Festify — Culture Works Canada" width="232" height="46"></a>
  <button class="nav-toggle" aria-expanded="false" aria-controls="nav-links" aria-label="Open menu"><span></span><span></span><span></span></button>
  <ul class="nav-links" id="nav-links">
    {"".join(f'<li><a href="{h}"{" aria-current=" + chr(34) + "page" + chr(34) if h == path else ""}>{t}</a></li>' for h, t in NAV if t not in ("Home",))}
  </ul>
  <a class="btn btn-primary" href="partners.html">Partner With Us</a>
</nav></div>
<main id="main">
"""

def footer(path):
    links1 = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV[1:5])
    return f"""</main>
<footer>
  <div class="foot-grid">
    <div class="foot-brand">
      <img src="assets/img/lockup-horizontal-reverse.svg" alt="DAAC Festify">
      <p>Multicultural festival production and event management — celebrating the music, art, food and heritage of the communities that make Canada home.</p>
    </div>
    <div><h4>Explore</h4><ul>{links1}</ul></div>
    <div><h4>Get involved</h4><ul>
      <li><a href="partners.html">Sponsorship</a></li>
      <li><a href="partners.html#vendors">Vendor participation</a></li>
      <li><a href="contact.html">Volunteer</a></li>
      <li><a href="media.html">Media &amp; press</a></li>
    </ul></div>
    <div><h4>Contact</h4><ul>
      <li>{ADDR.replace(", Canada", "")}</li>
      <li><a href="mailto:{MAIL}">{MAIL}</a></li>
      <li><a href="tel:+19050000000">{TEL}</a></li>
    </ul></div>
  </div>
  <div class="foot-legal"><div class="container">
    <span>&copy; <span id="year">2026</span> {LEGAL} &nbsp;&middot;&nbsp; {CORP}</span>
    <span><a href="privacy.html">Privacy</a> &nbsp;&middot;&nbsp; <a href="accessibility.html">Accessibility</a> &nbsp;&middot;&nbsp; <span class="leaf">&#127809;</span> Proudly incorporated in Ontario, Canada</span>
  </div></div>
</footer>
<script src="assets/js/main.js" defer></script>
</body>
</html>"""

def page_hero(crumb, h1, lede):
    return f"""<header class="page-hero">
  <img class="watermark" src="assets/img/icon-mono-white.svg" alt="" aria-hidden="true">
  <div class="container">
    <p class="crumbs"><a href="index.html">Home</a> &nbsp;/&nbsp; {crumb}</p>
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>
  </div>
</header>"""

CTA_BAND = """<section class="cta-band">
  <h2>Let&rsquo;s build Canada&rsquo;s next great cultural festival together.</h2>
  <p>Municipalities, tourism boards, sponsors, vendors and artists — we would love to hear from you.</p>
  <a class="btn btn-gold" href="contact.html">Contact us</a>
</section>"""

# ----------------------------------------------------------------- pages
pages = {}

SERVICES_META = [
    ("planning", "Festival planning &amp; concept development", "From first idea to approved plan — themes, budgets, venues, permits and cultural programming designed around each host community.",
     ["Festival concept &amp; theme design", "Budgeting &amp; financial planning", "Venue scouting &amp; municipal permits", "Cultural programming frameworks", "Risk &amp; safety planning", "Community consultation"]),
    ("production", "Event production &amp; on-site management", "Full production delivered with licensed Canadian suppliers — staging, sound, lighting and logistics executed to provincial safety standards.",
     ["Staging, audio &amp; lighting via licensed suppliers", "Site layout &amp; crowd-flow design", "Security, first aid &amp; emergency planning", "Vendor &amp; logistics coordination on site", "Accessibility infrastructure", "Post-event teardown &amp; reporting"]),
    ("talent", "Artist &amp; vendor coordination", "We recruit and manage local performers, artisans and food vendors — structured packages that put Canadian talent and small businesses first.",
     ["Local artist booking &amp; contracts", "Cultural performance curation", "Vendor application &amp; selection", "Stall packages (fee or 15&ndash;25% revenue share)", "Artist hospitality &amp; scheduling", "Minority-owned business outreach"]),
    ("sponsorship", "Sponsorship &amp; partnership development", "Tiered sponsorship programs with measurable returns — brand activations designed for Canada's multicultural audiences.",
     ["Title / Gold / Silver / Community tiers", "Municipal &amp; tourism board partnerships", "On-site brand activations", "Digital &amp; media sponsor features", "Post-event ROI reporting", "Grant &amp; public funding alignment"]),
    ("marketing", "Marketing, media &amp; digital promotion", "Multicultural campaigns across social platforms, community media and influencer networks — building audiences before, during and after every event.",
     ["Campaign strategy &amp; creative", "Social media management (IG, TikTok, YouTube)", "Influencer &amp; community partnerships", "Multilingual advertising", "Photo / video content production", "Email &amp; CRM programs"]),
]

# ---------- HOME ----------
svc_cards = "".join(
    f'<div class="card reveal"><div>{ICONS[i]}</div><h3>{t.replace(" &amp; ", " & ").split(" — ")[0] if False else t}</h3>'
    f'<p>{d}</p><a class="more" href="services.html#{a}">Learn more</a></div>'
    for i, (a, t, d, _b) in enumerate(SERVICES_META))

tiles_html = "".join(f'<div class="tile reveal">{t}</div>' for t in TILES)

pages["index.html"] = {
    "title": "DAAC Festify | Multicultural Festival Production in Canada",
    "desc": "Ontario-incorporated festival production company creating multicultural music, art and food festivals across Canada. Partner with us.",
    "body": f"""
<section class="hero">
  <div class="hero-grid">
    <div>
      <p class="kicker">Multicultural festival production &middot; Canada</p>
      <h1>Canada&rsquo;s Festival of&nbsp;Diversity.</h1>
      <p class="lede">DAAC Festify produces multicultural festivals that unite music, art, food and heritage — celebrating the communities that make Canada home, and creating real economic value for the cities that host them.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="partners.html">Partner With Us</a>
        <a class="btn btn-outline" href="festivals.html">Explore Our Festivals</a>
      </div>
    </div>
    <div class="hero-art" aria-hidden="true">
      <div class="ring ring-1"></div><div class="ring ring-2"></div>
      <img class="bloom" src="assets/img/icon.svg" alt="">
    </div>
  </div>
</section>

<div class="trust"><ul>
  <li>{CHECK} Incorporated in Ontario, Canada</li>
  <li>{CHECK} Headquartered in Mississauga</li>
  <li>{CHECK} Pilot festivals launching across Ontario</li>
  <li>{CHECK} Partnership-driven model</li>
</ul></div>

<section class="section">
  <div class="container split">
    <div class="prose reveal">
      <p class="kicker">Who we are</p>
      <h2>A festival company built for Canada&rsquo;s multicultural future</h2>
      <p>DAAC Festify Culture Works Canada is a festival production and event management company incorporated in Ontario. We design, produce and manage mid-scale cultural festivals in partnership with municipalities, tourism boards, cultural associations and sponsors.</p>
      <p>Every event we produce showcases Canadian and newcomer artists side by side, gives local vendors a marketplace, and turns cultural celebration into measurable community and economic benefit.</p>
      <a class="btn btn-outline" href="about.html">More about us</a>
    </div>
    <div class="fact-card reveal">
      <h3>Company facts</h3>
      <dl>
        <div><dt>Legal name</dt><dd>{LEGAL}</dd></div>
        <div><dt>Incorporated</dt><dd>March 19, 2026 &mdash; Business Corporations Act (Ontario)</dd></div>
        <div><dt>Corporation number</dt><dd>1001542523 (Ontario)</dd></div>
        <div><dt>Registered office</dt><dd>{ADDR}</dd></div>
      </dl>
    </div>
  </div>
</section>

<section class="section tint">
  <div class="container">
    <div class="section-head center"><p class="kicker">What we do</p>
      <h2>Five services, one celebration</h2>
      <p>End-to-end festival production — or any single piece of it — delivered with professional standards and cultural authenticity.</p>
      <div class="rule"></div></div>
    <div class="grid grid-5">{svc_cards}</div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head"><p class="kicker">Festivals</p>
      <h2>Upcoming festivals</h2>
      <p>Two pilot festivals launch in Ontario in 2026 — the start of a recurring, city-to-city multicultural circuit.</p>
      <div class="rule"></div></div>
    <div class="grid grid-2">
      <article class="fest-card reveal">
        <div class="fest-art">{POSTER_A}<span class="badge badge-plan badge-float">In planning &middot; 2026</span></div>
        <div class="fest-body"><p class="meta">Summer 2026 &middot; Greater Toronto Area</p>
          <h3>Ontario Multicultural Festival</h3>
          <p>A weekend of live music, dance, global cuisine and artisan markets celebrating the cultures of Ontario&rsquo;s communities. Lineup and venue announcements coming soon.</p></div>
      </article>
      <article class="fest-card reveal">
        <div class="fest-art">{POSTER_B}<span class="badge badge-plan badge-float">In planning &middot; 2026</span></div>
        <div class="fest-body"><p class="meta">Fall 2026 &middot; Ontario</p>
          <h3>Heritage &amp; Harvest Festival</h3>
          <p>A family-focused celebration of heritage, food and craft — cultural showcases, storytelling corners and a marketplace of local makers.</p></div>
      </article>
    </div>
  </div>
</section>

<section class="impact">
  <img class="watermark" src="assets/img/icon-mono-white.svg" alt="" aria-hidden="true">
  <div class="container impact-grid">
    <div class="reveal"><div class="stat">up to <span data-to="15">15</span></div><div class="stat-label">Local jobs per festival</div></div>
    <div class="reveal"><div class="stat"><span data-to="80">80</span>%</div><div class="stat-label">Canadian vendors &amp; artists</div></div>
    <div class="reveal"><div class="stat"><span data-to="5">5</span>+</div><div class="stat-label">Cultural communities per event</div></div>
    <div class="reveal"><div class="stat"><span data-to="100">100</span>+</div><div class="stat-label">Vendors engaged annually &mdash; target</div></div>
  </div>
</section>

<section class="section tint">
  <div class="container" style="display:flex;align-items:center;justify-content:space-between;gap:28px;flex-wrap:wrap;">
    <div style="max-width:560px;">
      <p class="kicker">Sponsorship</p>
      <h2>Reach engaged multicultural audiences</h2>
      <p style="color:var(--slate);">Title, Gold, Silver and Community packages — each with on-site activation, digital reach and a post-event ROI report.</p>
    </div>
    <a class="btn btn-primary" href="partners.html">View sponsorship packages</a>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head center"><p class="kicker">The Festify look</p>
      <h2>Colour, craft and celebration</h2>
      <p>Brand artwork from our identity system — festival photography joins the gallery with our 2026 pilot events.</p>
      <div class="rule"></div></div>
    <div class="tiles">{tiles_html}</div>
  </div>
</section>

{CTA_BAND}
""",
}

# ---------- ABOUT ----------
values_html = "".join(
    f'<div class="value reveal">{g}<h3>{t}</h3><p>{d}</p></div>' for g, t, d in [
        (GL_CREATE, "Creativity", "Unique cultural experiences that inspire imagination."),
        (GL_INCL, "Inclusivity", "Every festival welcomes all backgrounds and communities."),
        (GL_INTEG, "Integrity", "Honesty and transparency in every partnership."),
        (GL_COLLAB, "Collaboration", "Artists, communities and sponsors achieving together."),
        (GL_SUST, "Sustainability", "Eco-conscious events that respect people and place."),
    ])

pages["about.html"] = {
    "title": "About Us | DAAC Festify Culture Works Canada",
    "desc": "Meet DAAC Festify — a Mississauga-based, Ontario-incorporated cultural event company led by founder Mohsin Hassan Khan.",
    "body": page_hero("About", "About DAAC Festify",
                      "An Ontario-incorporated festival production company with one purpose: turning Canada's diversity into shared celebration, opportunity and growth.") + f"""
<section class="section">
  <div class="container split">
    <div class="prose reveal">
      <p class="kicker">Company overview</p>
      <h2>Incorporated in Ontario. Built for communities.</h2>
      <p><strong>{LEGAL}</strong> was incorporated under the <strong>Business Corporations Act (Ontario)</strong> on March 19, 2026, with its registered office in Mississauga. We are a multicultural festival production and event management company serving municipalities, tourism organizations, cultural associations and private sponsors.</p>
      <p>Our model is deliberately collaborative and low-overhead: we partner with licensed Canadian suppliers for staging, audio and security, hire local coordinators and seasonal teams for each event, and work with community organizations so every festival genuinely reflects the people it celebrates.</p>
      <p>Major Canadian cities host world-famous festivals — yet many growing communities remain underserved. DAAC Festify focuses on professional, mid-scale festivals that bring big-stage quality to these audiences while keeping spending in the local economy.</p>
    </div>
    <div class="fact-card reveal">
      <h3>Legal credentials</h3>
      <dl>
        <div><dt>Legal name</dt><dd>{LEGAL}</dd></div>
        <div><dt>Jurisdiction</dt><dd>Ontario, Canada &mdash; Business Corporations Act</dd></div>
        <div><dt>Corporation number</dt><dd>1001542523</dd></div>
        <div><dt>Incorporated</dt><dd>March 19, 2026</dd></div>
        <div><dt>Registered office</dt><dd>{ADDR}</dd></div>
        <div><dt>Contact</dt><dd>{MAIL}</dd></div>
      </dl>
    </div>
  </div>
</section>

<section class="section tint">
  <div class="container founder">
    <div class="founder-photo reveal">
      <img src="assets/img/icon.svg" alt="" aria-hidden="true" style="width:84px;">
      <span><strong>Mohsin Hassan Khan</strong><br>Founder &amp; Chief Executive Officer<br><em>Portrait coming soon</em></span>
    </div>
    <div class="prose reveal">
      <p class="kicker">Founder profile</p>
      <h2>Mohsin Hassan Khan</h2>
      <p>Mohsin Hassan Khan brings more than twelve years of cross-functional experience spanning <strong>project management and cultural event production</strong>. As founder and managing director of a construction and development firm, he has led complex, multi-stakeholder projects end to end — site operations, budgeting, vendor negotiation and workforce coordination.</p>
      <p>In parallel, under <strong>Dhan Arts and Culture (DAAC)</strong>, founded in 2018, he has organized and promoted music, art and community festivals, and built engaged digital audiences through culturally resonant content on TikTok, YouTube and Facebook.</p>
      <p>That combination — operational discipline from construction, creative instinct from cultural production — is the foundation of DAAC Festify: festivals that are imaginative on stage and rigorous behind it.</p>
      <ul style="list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:8px 26px;margin-top:6px;">
        {"".join(f'<li style="font-size:14.5px;color:#33445A;padding-left:22px;position:relative;"><span style="position:absolute;left:0;top:8px;width:10px;height:10px;background:var(--burg);clip-path:polygon(50% 0,68% 32%,100% 50%,68% 68%,50% 100%,32% 68%,0 50%,32% 32%);"></span>{s}</li>' for s in ["Project &amp; operations leadership", "Event planning &amp; production", "Budgeting &amp; cost control", "Vendor &amp; stakeholder management", "Digital media &amp; audience growth", "Health, safety &amp; compliance"])}
      </ul>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="grid grid-2">
      <div class="card reveal"><h3 style="font-family:var(--ff-display);font-size:21px;">Our vision</h3>
        <p style="font-size:15.5px;">To become Canada&rsquo;s leading multicultural festival production company — a nation where creativity connects communities, culture drives tourism, and every festival is a bridge between tradition and innovation.</p></div>
      <div class="card reveal"><h3 style="font-family:var(--ff-display);font-size:21px;">Our mission</h3>
        <p style="font-size:15.5px;">To revive, celebrate and promote cultural diversity through immersive, high-quality festivals that combine artistic performance, creative storytelling and genuine community collaboration.</p></div>
    </div>
    <div class="section-head center" style="margin-top:64px;"><p class="kicker">Values</p><h2>What we stand for</h2><div class="rule"></div></div>
    <div class="values">{values_html}</div>
  </div>
</section>

<section class="section tint">
  <div class="container">
    <div class="section-head"><p class="kicker">Canadian market alignment</p>
      <h2>Why Canada, why now</h2><div class="rule"></div></div>
    <div class="grid grid-3">
      <div class="card reveal"><h3>Multicultural demand</h3><p>More than one in five Canadians is foreign-born. Audiences increasingly seek inclusive, family-friendly cultural experiences that reflect who Canada actually is.</p></div>
      <div class="card reveal"><h3>Tourism &amp; the visitor economy</h3><p>Tourism contributes tens of billions of dollars to Canada&rsquo;s GDP each year. Cultural festivals extend visitor stays and push spending into hotels, restaurants and local retail.</p></div>
      <div class="card reveal"><h3>The mid-scale gap</h3><p>Flagship festivals concentrate in a few downtown cores. Growing cities and suburban communities are ready to host professional cultural events of their own — that&rsquo;s where we build.</p></div>
    </div>
  </div>
</section>
{CTA_BAND}
""",
}

# ---------- SERVICES ----------
svc_blocks = "".join(
    f"""<article class="svc" id="{a}">
  <div>{ICONS[i]}</div>
  <div><h3>{t}</h3><p>{d}</p>
    <ul>{"".join(f"<li>{b}</li>" for b in bullets)}</ul>
  </div>
</article>""" for i, (a, t, d, bullets) in enumerate(SERVICES_META))

pages["services.html"] = {
    "title": "Festival & Event Production Services | DAAC Festify",
    "desc": "Festival planning, event production, artist & vendor coordination, sponsorship development and event marketing across Ontario and Canada.",
    "body": page_hero("Services", "What we do",
                      "End-to-end festival production — or any single piece of it. Five services, delivered with professional standards and cultural authenticity.") + f"""
<section class="section">
  <div class="container" style="max-width:920px;">
    {svc_blocks}
  </div>
</section>
<section class="section tint">
  <div class="container" style="text-align:center;max-width:740px;">
    <h2>Planning an event or a partnership?</h2>
    <p style="color:var(--slate);margin:12px 0 28px;">Tell us about your community, venue or brand — we&rsquo;ll bring the production plan.</p>
    <a class="btn btn-primary" href="contact.html">Start the conversation</a>
  </div>
</section>
""",
}

# ---------- FESTIVALS ----------
pages["festivals.html"] = {
    "title": "Our Festivals & Upcoming Events | DAAC Festify",
    "desc": "Explore DAAC Festify's upcoming multicultural festivals in Ontario and our expansion roadmap to British Columbia and Alberta.",
    "body": page_hero("Festivals", "Festivals &amp; projects",
                      "Two Ontario pilot festivals launch the circuit in 2026. Each becomes an annual fixture — and the model travels city to city.") + f"""
<section class="section">
  <div class="container">
    <div class="grid grid-2">
      <article class="fest-card reveal">
        <div class="fest-art">{POSTER_A}<span class="badge badge-plan badge-float">In planning &middot; 2026</span></div>
        <div class="fest-body"><p class="meta">Summer 2026 &middot; Greater Toronto Area</p>
          <h3>Ontario Multicultural Festival</h3>
          <p>Our flagship pilot: a weekend of live music and dance, a global food court, artisan markets and family programming — five or more cultural communities sharing one stage. Venue and lineup announcements to follow.</p></div>
      </article>
      <article class="fest-card reveal">
        <div class="fest-art">{POSTER_B}<span class="badge badge-plan badge-float">In planning &middot; 2026</span></div>
        <div class="fest-body"><p class="meta">Fall 2026 &middot; Ontario</p>
          <h3>Heritage &amp; Harvest Festival</h3>
          <p>A harvest-season celebration of heritage and craft — cultural showcases, storytelling corners, workshops and a marketplace built around local and minority-owned small businesses.</p></div>
      </article>
    </div>
  </div>
</section>

<section class="section tint">
  <div class="container split">
    <div>
      <div class="section-head"><p class="kicker">Roadmap</p>
        <h2>From Ontario pilots to a national circuit</h2><div class="rule"></div></div>
      <ul class="timeline">
        <li class="reveal"><span class="when">2026 &mdash; Year one</span><h3>Two pilot festivals in Ontario</h3><p>Launch, learn and prove the model — local teams, local vendors, measurable community impact.</p></li>
        <li class="reveal"><span class="when">2027 &mdash; Year two</span><h3>Annual editions &amp; winter programming</h3><p>Return editions of both pilots plus indoor winter showcases to extend the season.</p></li>
        <li class="reveal"><span class="when">2028 &mdash; Year three</span><h3>British Columbia &amp; Alberta</h3><p>The circuit expands west with municipal and tourism-board partners in new host cities.</p></li>
        <li class="reveal"><span class="when">2029+</span><h3>A recurring national calendar</h3><p>City-to-city multicultural festivals under one trusted brand — Canada&rsquo;s festival of diversity.</p></li>
      </ul>
    </div>
    <div class="card reveal" style="align-self:start;">
      <h3 style="font-family:var(--ff-display);font-size:21px;margin-bottom:10px;">Artists &amp; vendors — get on the list</h3>
      <p style="font-size:15px;">Applications open ahead of each festival. Join the interest list now and we&rsquo;ll contact you when registration opens for 2026.</p>
      <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:18px;">
        <a class="btn btn-primary" href="contact.html">Join the interest list</a>
        <a class="btn btn-outline" href="partners.html#vendors">Vendor info</a>
      </div>
    </div>
  </div>
</section>
{CTA_BAND}
""",
}

# ---------- IMPACT ----------
pages["impact.html"] = {
    "title": "Community & Economic Impact | DAAC Festify",
    "desc": "How our festivals create local jobs, support Canadian vendors and artists, grow tourism and build inclusive communities.",
    "body": page_hero("Impact", "Community impact",
                      "A festival weekend is two days. The benefit — jobs, vendor income, tourism spending, community pride — lasts much longer.") + f"""
<section class="section">
  <div class="container">
    <div class="grid grid-3">
      <div class="card reveal">{IC_PROD}<h3>Job creation</h3><p>Each festival creates 10&ndash;15 temporary roles plus 3&ndash;4 paid coordinator positions — technicians, stagehands, security, hospitality and event staff hired locally.</p></div>
      <div class="card reveal">{IC_TALENT}<h3>Local vendor support</h3><p>70&ndash;80% of vendors and performers at every event are Canadian, with deliberate outreach to minority- and women-owned small businesses.</p></div>
      <div class="card reveal">{GL_INCL.replace('class="glyph"', 'class="icon"')}<h3>Multicultural inclusion</h3><p>Five or more cultural communities take part in each festival — with accessible facilities, multilingual signage and discounted community tickets.</p></div>
      <div class="card reveal">{IC_MKT}<h3>Tourism contribution</h3><p>Festivals pull visitors into host cities — and visitor spending flows to hotels, restaurants, transport and local attractions around every event weekend.</p></div>
      <div class="card reveal">{GL_SUST.replace('class="glyph"', 'class="icon"')}<h3>Sustainability</h3><p>A 70% waste-diversion target, refill water stations, paperless ticketing and local sourcing keep each festival&rsquo;s footprint small.</p></div>
      <div class="card reveal">{IC_SPONSOR}<h3>Volunteer &amp; youth engagement</h3><p>Structured volunteer programs with universities and community groups build skills, references and civic pride for hundreds of participants.</p></div>
    </div>
  </div>
</section>

<section class="impact">
  <img class="watermark" src="assets/img/icon-mono-white.svg" alt="" aria-hidden="true">
  <div class="container impact-grid">
    <div><div class="stat">up to <span data-to="15">15</span></div><div class="stat-label">Local jobs per festival</div></div>
    <div><div class="stat"><span data-to="80">80</span>%</div><div class="stat-label">Canadian vendors &amp; artists</div></div>
    <div><div class="stat"><span data-to="70">70</span>%</div><div class="stat-label">Waste diversion target</div></div>
    <div><div class="stat"><span data-to="100">100</span>+</div><div class="stat-label">Vendors engaged annually &mdash; target</div></div>
  </div>
</section>

<section class="section tint">
  <div class="container split">
    <div class="prose reveal">
      <p class="kicker">Our commitment</p>
      <h2>Festivals that give more than they take</h2>
      <p>We design every event around Canada&rsquo;s public priorities: multicultural inclusion, accessible participation, environmental responsibility and local economic development. Impact isn&rsquo;t a by-product of our festivals — it is the brief.</p>
      <p>After each event we publish results to our municipal and sponsor partners: attendance, jobs created, vendor sales, waste diverted and community participation — so every stakeholder can see exactly what the festival delivered.</p>
    </div>
    <div class="card reveal" style="align-self:center;">
      <h3 style="font-family:var(--ff-display);font-size:21px;margin-bottom:10px;">Volunteer with us</h3>
      <p style="font-size:15px;">Students and community members: gain event experience, training and a reference — and help your community celebrate.</p>
      <a class="btn btn-primary" style="margin-top:16px;" href="contact.html">Register interest</a>
    </div>
  </div>
</section>
{CTA_BAND}
""",
}

# ---------- PARTNERS ----------
def tier(name, tagline, items, flag=False):
    return (f'<div class="card tier{" tier-flag" if flag else ""} reveal">'
            + (f'<span class="flag">Flagship</span>' if flag else "")
            + f'<h3>{name}</h3><p style="font-size:13.5px;color:#9A6F14;font-weight:700;letter-spacing:.06em;text-transform:uppercase;">{tagline}</p>'
            + "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
            + '<p class="price-note">Custom pricing per festival &mdash; request the sponsorship deck.</p></div>')

tiers_html = (
    tier("Title Sponsor", "Own the festival", ["Festival naming rights", "Main-stage branding", "Premier on-site activation", "Full digital &amp; media campaign", "VIP hosting package", "Post-event ROI report"], flag=True)
    + tier("Gold Sponsor", "Lead a stage or zone", ["Stage / zone naming", "On-site booth &amp; activation", "Digital features &amp; social content", "Logo on all event materials", "Post-event ROI report"])
    + tier("Silver Sponsor", "Be seen everywhere", ["On-site signage placements", "Social media mentions", "Program &amp; website listing", "Booth option"])
    + tier("Community Partner", "Local &amp; cultural organizations", ["Community-zone presence", "Program &amp; website listing", "Workshop or showcase hosting", "Affordable local packages"]))

pages["partners.html"] = {
    "title": "Sponsorship & Partnerships | DAAC Festify",
    "desc": "Sponsorship packages, municipal partnerships and vendor opportunities with Canada's festival of diversity.",
    "body": page_hero("Partners", "Partners &amp; sponsorship",
                      "Multicultural audiences, family footfall and genuine community goodwill — packaged into sponsorships that report real returns.") + f"""
<section class="section">
  <div class="container">
    <div class="section-head"><p class="kicker">Sponsorship</p>
      <h2>Four ways to join the festival</h2>
      <p>Every tier includes brand presence at the event, digital visibility and a post-event report covering attendance, engagement and reach.</p>
      <div class="rule"></div></div>
    <div class="grid grid-4">{tiers_html}</div>
  </div>
</section>

<section class="section tint">
  <div class="container split">
    <div class="prose reveal">
      <p class="kicker">Municipal &amp; institutional partners</p>
      <h2>For cities, tourism boards and cultural associations</h2>
      <p>We co-create festivals with municipal cultural offices, tourism organizations and community associations — filling gaps in local event calendars rather than competing with existing programming.</p>
      <p>Partners contribute venues, permits and promotion; we deliver concept, production, vendors, artists and reporting. The result: a professional cultural festival your community owns and is proud of.</p>
      <a class="btn btn-primary" href="contact.html">Discuss a partnership</a>
    </div>
    <div class="prose reveal" id="vendors">
      <p class="kicker">Vendors &amp; artisans</p>
      <h2>Sell where the city celebrates</h2>
      <p>Food trucks, artisans, cultural merchandise and family activities — vendor packages are a stall fee or a 15&ndash;25% revenue share, with priority for local and minority-owned businesses.</p>
      <ol style="margin:0 0 18px 20px;color:#33445A;font-size:15px;display:grid;gap:8px;">
        <li><strong>Apply</strong> — tell us what you make or serve.</li>
        <li><strong>Get matched</strong> — we place you in the right zone and festival.</li>
        <li><strong>Sell &amp; grow</strong> — reach thousands of attendees in one weekend.</li>
      </ol>
      <a class="btn btn-outline" href="contact.html">Apply as a vendor</a>
    </div>
  </div>
</section>
{CTA_BAND}
""",
}

# ---------- MEDIA ----------
pages["media.html"] = {
    "title": "Media & Gallery | DAAC Festify",
    "desc": "Photos, videos and press resources from DAAC Festify's multicultural festivals and cultural events.",
    "body": page_hero("Media", "Media &amp; gallery",
                      "Brand artwork today — festival photography, video and press coverage arrive with our 2026 pilot events.") + f"""
<section class="section">
  <div class="container">
    <div class="tiles">{tiles_html}</div>
    <p style="font-size:13.5px;color:#9AA5B1;margin-top:14px;">Artwork from the DAAC Festify identity system. Event photography and video will appear here after our first festivals in 2026.</p>
  </div>
</section>
<section class="section tint">
  <div class="container split">
    <div class="prose reveal">
      <p class="kicker">Press kit</p>
      <h2>Media resources</h2>
      <p><strong>Boilerplate.</strong> DAAC Festify Culture Works Canada Ltd. is a multicultural festival production and event management company incorporated in Ontario (Corporation No. 1001542523). Headquartered in Mississauga, the company produces music, art, food and heritage festivals in partnership with municipalities, tourism boards, cultural associations and sponsors, launching with two Ontario pilot festivals in 2026.</p>
      <p><strong>Media contact:</strong> <a href="mailto:{MAIL}">{MAIL}</a></p>
      <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:8px;">
        <a class="btn btn-outline" href="assets/img/icon-512.png" download>Logo (PNG)</a>
        <a class="btn btn-outline" href="assets/img/lockup-horizontal.svg" download>Logo lockup (SVG)</a>
      </div>
    </div>
    <div class="card reveal" style="align-self:center;">
      <h3 style="font-family:var(--ff-display);font-size:21px;margin-bottom:10px;">Follow the festival</h3>
      <p style="font-size:15px;">@daacfestify — Instagram, TikTok and YouTube channels launch alongside our first festival season. Media and creators: get in touch for early access.</p>
      <a class="btn btn-primary" style="margin-top:16px;" href="contact.html">Media inquiries</a>
    </div>
  </div>
</section>
""",
}

# ---------- CONTACT ----------
pages["contact.html"] = {
    "title": "Contact DAAC Festify | Mississauga, Ontario",
    "desc": "Contact DAAC Festify Culture Works Canada Ltd. — sponsorships, vendor applications, municipal partnerships and media inquiries.",
    "body": page_hero("Contact", "Contact us",
                      "Sponsorship, partnership, vendor, artist, volunteer or media — tell us who you are and we'll reply within two business days.") + f"""
<section class="section">
  <div class="container split" style="align-items:start;">
    <div class="reveal">
      <form id="contact-form" name="contact" method="POST" action="/" data-netlify="true" netlify-honeypot="company-website">
        <input type="hidden" name="form-name" value="contact">
        <p class="hp"><label>Leave this field empty <input type="text" name="company-website" tabindex="-1" autocomplete="off"></label></p>
        <div class="form-grid">
          <div><label for="f-name">Full name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
          <div><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
          <div><label for="f-org">Organization <span style="color:#9AA5B1;font-weight:500;">(optional)</span></label><input id="f-org" name="organization" type="text" autocomplete="organization"></div>
          <div><label for="f-interest">I&rsquo;m interested in</label>
            <select id="f-interest" name="interest">
              <option>Sponsorship</option><option>Municipal / tourism partnership</option>
              <option>Vendor participation</option><option>Performing as an artist</option>
              <option>Volunteering</option><option>Media</option><option selected>General inquiry</option>
            </select></div>
          <div class="full"><label for="f-msg">Message</label><textarea id="f-msg" name="message" required></textarea></div>
          <div class="full"><button class="btn btn-primary" type="submit">Send message</button>
            <p class="form-note">Protected against spam. By submitting, you consent to DAAC Festify contacting you about your inquiry. We never sell your information.</p></div>
        </div>
      </form>
    </div>
    <aside class="contact-aside reveal">
      <h3>Reach us directly</h3>
      <div class="row"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 6h16v12H4z" stroke="#7E1F2E" stroke-width="1.8"/><path d="m4 7 8 6 8-6" stroke="#7E1F2E" stroke-width="1.8"/></svg><span><strong>Email</strong><br><a href="mailto:{MAIL}">{MAIL}</a></span></div>
      <div class="row"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M6 3h4l2 5-2.5 1.5a12 12 0 0 0 5 5L16 12l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 4 5a2 2 0 0 1 2-2Z" stroke="#7E1F2E" stroke-width="1.8"/></svg><span><strong>Phone</strong><br><a href="tel:+19050000000">{TEL}</a></span></div>
      <div class="row"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 21s7-6.1 7-11a7 7 0 1 0-14 0c0 4.9 7 11 7 11Z" stroke="#7E1F2E" stroke-width="1.8"/><circle cx="12" cy="10" r="2.6" stroke="#7E1F2E" stroke-width="1.8"/></svg><span><strong>Registered office</strong><br>{ADDR}</span></div>
      <div class="row"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="9" stroke="#7E1F2E" stroke-width="1.8"/><path d="M12 7v5l3.2 2" stroke="#7E1F2E" stroke-width="1.8"/></svg><span><strong>Response time</strong><br>Within 2 business days</span></div>
      <p style="font-size:12.5px;color:#9AA5B1;margin-top:8px;">{LEGAL} &middot; {CORP}</p>
    </aside>
  </div>
  <div class="container" style="margin-top:44px;">
    <iframe class="map-frame" title="Map — DAAC Festify registered office, 448 Gibraltar Drive Unit 9, Mississauga"
      src="https://maps.google.com/maps?q=448%20Gibraltar%20Drive%2C%20Mississauga%2C%20ON%20L5T%202N8&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
  </div>
</section>
""",
}

# ---------- PRIVACY ----------
pages["privacy.html"] = {
    "title": "Privacy Policy | DAAC Festify",
    "desc": "How DAAC Festify Culture Works Canada Ltd. collects, uses and protects personal information.",
    "body": page_hero("Privacy", "Privacy policy",
                      "Effective June 2026 — how we collect, use and protect your information.") + f"""
<section class="section"><div class="container prose" style="max-width:780px;">
  <p><strong>{LEGAL}</strong> (&ldquo;DAAC Festify&rdquo;, &ldquo;we&rdquo;) respects your privacy and handles personal information in accordance with the Personal Information Protection and Electronic Documents Act (PIPEDA) and applicable Ontario law.</p>
  <h3 style="margin:26px 0 10px;">What we collect</h3>
  <p>When you contact us through this website we collect the information you provide: name, email address, organization, the nature of your interest and your message. We do not collect payment information through this site.</p>
  <h3 style="margin:26px 0 10px;">How we use it</h3>
  <p>Only to respond to your inquiry and manage the partnership, vendor, artist, volunteer or media relationship you requested. We do not sell or rent personal information. We share it only with service providers needed to operate this website and our communications, under appropriate safeguards.</p>
  <h3 style="margin:26px 0 10px;">Email consent</h3>
  <p>Consistent with Canada&rsquo;s Anti-Spam Legislation (CASL), we send commercial electronic messages only with your consent, and every message includes a working unsubscribe mechanism.</p>
  <h3 style="margin:26px 0 10px;">Analytics &amp; cookies</h3>
  <p>This site may use privacy-respecting analytics to understand aggregate visits. No advertising trackers are used.</p>
  <h3 style="margin:26px 0 10px;">Access &amp; questions</h3>
  <p>To access, correct or delete your personal information, or to ask any privacy question, contact <a href="mailto:{MAIL}">{MAIL}</a> or write to our registered office: {ADDR}.</p>
</div></section>
""",
}

# ---------- ACCESSIBILITY ----------
pages["accessibility.html"] = {
    "title": "Accessibility Statement | DAAC Festify",
    "desc": "DAAC Festify's commitment to accessible digital experiences and accessible festivals.",
    "body": page_hero("Accessibility", "Accessibility statement",
                      "Accessible by design — on this website and at every festival we produce.") + f"""
<section class="section"><div class="container prose" style="max-width:780px;">
  <p>{LEGAL} is committed to providing experiences that are accessible to everyone, consistent with the Accessibility for Ontarians with Disabilities Act (AODA) and the Accessible Canada Act.</p>
  <h3 style="margin:26px 0 10px;">This website</h3>
  <p>We build to Web Content Accessibility Guidelines (WCAG) 2.1 Level AA: semantic structure, keyboard navigability, visible focus indicators, sufficient colour contrast, descriptive alternative text and reduced-motion support. If you encounter a barrier on this site, please tell us at <a href="mailto:{MAIL}">{MAIL}</a> — we aim to fix issues promptly.</p>
  <h3 style="margin:26px 0 10px;">Our festivals</h3>
  <p>Accessibility is part of every event plan: step-free routes and viewing areas, accessible washrooms, sensory-friendly zones and quiet hours, sign-language interpretation for key performances where possible, multilingual signage, and discounted or free community tickets so cost is never the barrier to celebration.</p>
  <h3 style="margin:26px 0 10px;">Feedback</h3>
  <p>We welcome accessibility feedback of any kind — about this website or an event — at <a href="mailto:{MAIL}">{MAIL}</a> or {ADDR}.</p>
</div></section>
""",
}

# ---------- 404 ----------
pages["404.html"] = {
    "title": "Page Not Found | DAAC Festify",
    "desc": "The page you were looking for could not be found.",
    "body": f"""
<section class="section" style="text-align:center;">
  <div class="container" style="max-width:560px;">
    <img src="assets/img/icon.svg" alt="" style="width:120px;margin:0 auto 26px;">
    <h1 style="font-size:40px;">Page not found</h1>
    <p style="color:var(--slate);margin:14px 0 30px;">The page you&rsquo;re looking for doesn&rsquo;t exist or has moved. Let&rsquo;s get you back to the celebration.</p>
    <a class="btn btn-primary" href="index.html">Back to home</a>
  </div>
</section>
""",
}

# ----------------------------------------------------------------- write
for path, p in pages.items():
    html = head(p["title"], p["desc"], path) + p["body"] + footer(path)
    with open(os.path.join(SITE, path), "w", encoding="utf-8") as f:
        f.write(html)
    print("built", path)

with open(os.path.join(SITE, "robots.txt"), "w", encoding="utf-8") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")

urls = "".join(f"  <url><loc>{BASE}/{'' if p == 'index.html' else p}</loc></url>\n"
               for p in pages if p != "404.html")
with open(os.path.join(SITE, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")

with open(os.path.join(SITE, "site.webmanifest"), "w", encoding="utf-8") as f:
    f.write('{"name":"DAAC Festify","short_name":"DAAC Festify","icons":[{"src":"assets/img/icon-512.png",'
            '"sizes":"512x512","type":"image/png"}],"theme_color":"#14233A","background_color":"#FBF6EE","display":"browser"}')

print("built robots.txt, sitemap.xml, site.webmanifest")
print("DONE -", len(pages), "pages")
