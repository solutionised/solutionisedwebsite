"""Builds the Solutionised website into the repo root.

python3 build.py            -> site for Azure Static Web Apps (links like aylanex/)
python3 build.py --preview  -> same pages, links end in index.html (for previewing anywhere)
"""
import json, sys, datetime, pathlib, html, hashlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

PREVIEW = "--preview" in sys.argv
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site-preview" if PREVIEW else ROOT
YEAR = 2026
_ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"
def _ver(name):  # short content hash, so browsers and Cloudflare fetch a changed file at once
    return hashlib.sha1((_ASSETS / name).read_bytes()).hexdigest()[:8]
CSS_V, JS_V, PLAYER_V, MENU_V = _ver("styles.css"), _ver("slides.js"), _ver("player.js"), _ver("menu.js")
SITE = "https://www.solutionised.com"

COMPANY = {
    "name": "Solutionised Ltd",
    "number": "SC887953",
    "office": "1 The Carriages, Northern Road, Kintore, Aberdeenshire AB51 0TL",
    "ico": "ZC162969",
    "email": "enquiries@solutionised.com",
    "ce_cert": "69378b22-d1a4-47d0-8637-d3ec86e3a2d9",
}

ORG_LD = {
    "@context": "https://schema.org", "@type": "Organization", "name": "Solutionised", "legalName": "Solutionised Ltd",
    "url": SITE + "/", "logo": SITE + "/assets/icon-512.png", "email": "enquiries@solutionised.com",
    "address": {"@type": "PostalAddress", "streetAddress": "1 The Carriages, Northern Road", "addressLocality": "Kintore",
                "addressRegion": "Aberdeenshire", "postalCode": "AB51 0TL", "addressCountry": "GB"},
    "identifier": {"@type": "PropertyValue", "propertyID": "Companies House", "value": "SC887953"},
    "brand": [{"@type": "Brand", "name": "Aylanex"}, {"@type": "Brand", "name": "Diarynex"}],
}

def app_ld(name, desc, url, category):
    return {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": name, "description": desc, "url": url,
            "applicationCategory": category, "operatingSystem": "Web browser",
            "publisher": {"@type": "Organization", "name": "Solutionised Ltd", "url": SITE + "/"}}

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(items, 1)]}

# ---------- icons (simple line icons, drawn for this site) ----------
def icon(name):
    paths = {
        "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6l8-3z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
        "id": '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2.2"/><path d="M5.8 16c.6-1.6 1.8-2.4 3.2-2.4s2.6.8 3.2 2.4M14 10h4M14 13h4"/>',
        "cloud": '<path d="M7 18h10a4 4 0 0 0 .6-8A6 6 0 0 0 6.2 9.3 4.4 4.4 0 0 0 7 18z"/>',
        "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.6 3.8 5.6 3.8 9s-1.2 6.4-3.8 9c-2.6-2.6-3.8-5.6-3.8-9S9.4 5.6 12 3z"/>',
        "lock": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
        "key": '<circle cx="8" cy="12" r="3.5"/><path d="M11.5 12H21M17 12v3M20 12v2"/>',
        "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
        "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
        "tools": '<path d="M14.5 5.5a4 4 0 0 0-5 5L4 16l4 4 5.5-5.5a4 4 0 0 0 5-5l-2.5 2.5-2.5-.5-.5-2.5 2.5-2.5z"/>',
        "clipboard": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4h6v3H9zM8.5 12l2 2 4-4M8.5 17h7"/>',
        "support": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
        "code": '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13.5 5l-3 14"/>',
    }
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
            + paths[name] + '</svg>')

TRUST = [
    ("shield", "Cyber Essentials certified", f"Solutionised Ltd, certificate {COMPANY['ce_cert']}"),
    ("id", "Registered with the ICO", f"The UK's data protection regulator, registration {COMPANY['ico']}"),
    ("cloud", "Hosted in the UK", "Product data is kept on Microsoft Azure, UK South"),
    ("globe", "Protected by Cloudflare", "Website security and protection from harmful bots"),
    ("key", "Two-step sign-in", "Every Diarynex business account uses two-step sign-in or a passkey"),
    ("lock", "Card payments by Stripe", "For Diarynex: PCI DSS Level 1, and card details never reach Diarynex"),
]

def trust_list(short=False):
    items = "".join(
        f'<li>{icon(i)}<span><strong>{html.escape(t)}</strong>' + ("" if short else f'<span>{html.escape(d)}</span>') + '</span></li>'
        for i, t, d in TRUST)
    return f'<ul class="trust{" titles-only" if short else ""}">{items}</ul>'

# ---------- page shell ----------
NAV = [("", "Home"), ("aylanex/", "Aylanex"), ("diarynex/", "Diarynex"), ("security/", "Trust & security"), ("about/", "About"), ("contact/", "Contact")]
FOOT = [("privacy/", "Privacy"), ("cookies/", "Cookies"), ("terms/", "Website terms"), ("accessibility/", "Accessibility"), ("company/", "Company information"), ("contact/", "Contact")]

def link(prefix, path):
    if PREVIEW:
        return prefix + (path + "index.html")
    return prefix + path if path else (prefix or "./")

def page(path, title, description, body, hero=None, small=False, slides=False, player=False, jsonld=None):
    depth = path.count("/")
    prefix = "../" * depth
    if path == "404":  # served at any depth, so it uses links from the site root
        prefix = "/"
    canonical = SITE + "/" + path
    nav = "".join(
        f'<li><a href="{link(prefix, p)}"{" aria-current=\"page\"" if p == path else ""}>{html.escape(n)}</a></li>'
        for p, n in NAV)
    foot = "".join(f'<li><a href="{link(prefix, p)}">{html.escape(n)}</a></li>' for p, n in FOOT)
    hero_html = ""
    if hero:
        h1, sub = hero
        hero_html = (f'<section class="hero{" small" if small else ""}"><h1>{h1}</h1>'
                     + (f"<p>{sub}</p>" if sub else "") + "</section>")
    doc = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Solutionised">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/assets/share.png">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1b2a5c">{"".join(chr(10) + '<script type="application/ld+json">' + json.dumps(j, ensure_ascii=False).replace("</", "<\\/") + "</script>" for j in (jsonld or []))}
<link rel="icon" href="{prefix}assets/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{prefix}assets/styles.css?v={CSS_V}">
<script src="{prefix}assets/menu.js?v={MENU_V}" defer></script>{f'''
<script src="{prefix}assets/slides.js?v={JS_V}" defer></script>''' if slides else ""}{f'''
<script src="{prefix}assets/player.js?v={PLAYER_V}" defer></script>''' if player else ""}
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="site-header">
  <div class="bar">
    <a class="brand" href="{link(prefix, '')}"><img src="{prefix}assets/logo-white.png" alt="Solutionised Ltd home" width="260" height="80"></a>
    <button type="button" class="menu-btn" aria-expanded="false" aria-controls="main-nav"><span class="menu-icon" aria-hidden="true"></span>Menu</button>
    <nav id="main-nav" class="main-nav" aria-label="Main"><ul class="nav">{nav}</ul></nav>
  </div>
</header>
{hero_html}
<main id="main">
{body}
</main>
<footer class="cta">
  <nav aria-label="Footer"><ul class="foot-links">{foot}</ul></nav>
  <p class="small">© {YEAR} {COMPANY['name']} · Company No. {COMPANY['number']} · ICO Reg. {COMPANY['ico']}</p>
</footer>
</body>
</html>
"""
    target = OUT / path / "index.html" if path else OUT / "index.html"
    if path == "404":
        target = OUT / "404.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(doc, encoding="utf-8")

def L(path, depth):  # link helper inside bodies
    return link("../" * depth, path)

# ---------- pages ----------
def home():
    d = 0
    body = f"""
<section class="section">
  <div class="wrap">
    <h2 class="big">Why Choose Solutionised?</h2>
    <div class="prose">
      <p class="lead">Solutionised is a Scottish software company. We build and run two flagship products, <strong>Aylanex</strong>, for safety, compliance and operations, and <strong>Diarynex</strong>, for online booking, and create bespoke platforms for organisations.</p>
      <p>Both are built, hosted and supported by us from the UK, with your data kept on Microsoft Azure in the UK. Solutionised holds Cyber Essentials certification and is registered with the Information Commissioner's Office.</p>
      <p>As a small, focused team we work closely with every customer. We listen, we answer quickly, and we keep improving our products with the people who use them. Where a customer needs something more, we can also tailor, integrate or build software around the way they work.</p>
    </div>
  </div>
</section>
<section class="section tight" aria-labelledby="products">
  <div class="wrap">
    <h2 class="big" id="products">Our Flagship Products</h2>
    <div class="cards">
      <article class="card product">
        <h3 class="title">Aylanex</h3>
        <p class="kicker">Safety, compliance and operations</p>
        <p>Nine modules in one secure online system: incident management, immediate event notification, crisis management, business risks, change management, compliance monitoring, documents, equipment and carbon. Built for organisations that need clear records, the right approvals and evidence ready for an audit.</p>
        <p class="actions"><a class="btn navy" href="{L('aylanex/', d)}">About Aylanex</a></p>
      </article>
      <article class="card product">
        <h3 class="title">Diarynex</h3>
        <p class="kicker">Online booking for your business</p>
        <p>Simple online booking for UK sole traders and small teams: salons, clinics and service professionals. Customers book 24/7, payments go straight to your own Stripe account with no commission, and reminders go out automatically.</p>
        <p class="actions"><a class="btn navy" href="{L('diarynex/', d)}">About Diarynex</a></p>
      </article>
    </div>
  </div>
</section>
<section class="section tight" aria-labelledby="bespoke">
  <div class="wrap">
    <div class="bespoke">
      <h2 id="bespoke">Bespoke and customisable platforms</h2>
      <p>Have an idea for a new platform? We create new bespoke and customisable platforms for organisations, designed, built and hosted around the way you work.</p>
      <p><a class="btn" href="{L('contact/', d)}">Contact us to enquire</a></p>
    </div>
  </div>
</section>
<section class="section tight">
  <div class="wrap">
    <div class="cards three">
      <article class="card">
        <h3 class="title">Cutting Edge Innovation</h3>
        <p class="kicker">Our vision</p>
        <p>We combine innovation and expertise to build software that solves real operational problems and helps organisations grow.</p>
      </article>
      <article class="card">
        <h3 class="title">Tailored Problem Solving</h3>
        <p class="kicker">Built around you</p>
        <p>Our products are shaped by the people who use them. Where you need more, we tailor, integrate or build around the way you work.</p>
      </article>
      <article class="card">
        <h3 class="title">Reliable Technology Services</h3>
        <p class="kicker">Secure by design</p>
        <p>UK hosting on Microsoft Azure, Cloudflare protection, secure sign-in and Cyber Essentials certification, as standard.</p>
      </article>
    </div>
  </div>
</section>
<section class="section tight">
  <div class="wrap">
    <div class="panel">
      <h2>Our Expertise</h2>
      <p>How Solutionised uses technology to solve problems and drive growth.</p>
      <ul class="tiles">
        <li>{icon('clipboard')}Compliance software</li>
        <li>{icon('calendar')}Online booking</li>
        <li>{icon('cloud')}UK cloud hosting on Azure</li>
        <li>{icon('code')}Customised software</li>
        <li>{icon('tools')}Onboarding and set-up</li>
        <li>{icon('support')}UK technical support</li>
      </ul>
    </div>
  </div>
</section>
<section class="section tight" aria-labelledby="trust">
  <div class="wrap">
    <h2 class="big" id="trust">Security you can rely on</h2>
    {trust_list(short=True)}
  </div>
</section>
"""
    page("", "Solutionised | UK software for compliance and online booking",
         "Scottish software company behind Aylanex, for safety and compliance, and Diarynex, for online booking. UK hosted and Cyber Essentials certified.",
         body, hero=("Innovative technology solutions to transform your challenges into opportunities",
                     "Home of Aylanex and Diarynex, built and supported in the UK"), jsonld=[ORG_LD, {"@context": "https://schema.org", "@type": "WebSite", "name": "Solutionised", "url": SITE + "/"}])

from aylanex_modules import MODULES, LEVELS, SKILL_LOG, PLATFORM_STANDARD, PLATFORM_OPTIONS

AY_MEDIA = pathlib.Path(__file__).resolve().parent.parent / "assets" / "media" / "aylanex"

def ay_video(slug, level, label, prefix):
    """A level's video if its file exists, otherwise a coming-soon panel."""
    name = f"{slug}-{level}"
    if (AY_MEDIA / f"{name}.mp4").exists():
        poster = f' poster="{prefix}assets/media/aylanex/{name}.jpg"' if (AY_MEDIA / f"{name}.jpg").exists() else ""
        return (f'<div class="video-frame"><video controls preload="none" playsinline{poster} aria-label="{html.escape(label)}">'
                f'<source src="{prefix}assets/media/aylanex/{name}.mp4" type="video/mp4"></video></div>')
    return '<div class="video-soon" role="img" aria-label="Video coming soon"><span>&#9654;</span><p>Video coming soon</p></div>'

def ay_has_video(slug, level):
    return (AY_MEDIA / f"{slug}-{level}.mp4").exists()

def two_columns(heading, left_title, left_items, right_title, right_items, right_sub=None, hid="whats-in"):
    inc = "".join(f"<li>{html.escape(x)}</li>" for x in left_items)
    if right_items and isinstance(right_items[0], tuple):
        opt = "".join(f"<li><strong>{html.escape(t)}</strong><span>{html.escape(d)}</span></li>" for t, d in right_items)
        right = f'<ul class="options">{opt}</ul>'
    else:
        right = '<ul class="ticks">' + "".join(f"<li>{html.escape(x)}</li>" for x in right_items) + "</ul>"
    sub = f'<p class="col-sub">{html.escape(right_sub)}</p>' if right_sub else ""
    return f"""
<section class="section tight" aria-labelledby="{hid}">
  <div class="wrap">
    <h2 class="big" id="{hid}">{html.escape(heading)}</h2>
    <div class="two-col">
      <div class="col-card"><h3>{html.escape(left_title)}</h3><ul class="ticks">{inc}</ul></div>
      <div class="col-card"><h3>{html.escape(right_title)}</h3>{sub}{right}</div>
    </div>
  </div>
</section>"""

def aylanex():
    d = 1
    rows = ""
    grid_mods = sorted(MODULES + [dict(SKILL_LOG, soon=True)], key=lambda x: x["name"].lower())
    for m in grid_mods:
        soon = m.get("soon")
        cells = ""
        for key, label in LEVELS:
            href = L(f"aylanex/{m['slug']}/", d - 0).replace("../aylanex/", "") if False else f"{m['slug']}/" + ("index.html" if PREVIEW else "") + f"#{key}"
            if ay_has_video(m["slug"], key):
                name = f"{m['slug']}-{key}"
                poster = f"../assets/media/aylanex/{name}.jpg" if (AY_MEDIA / f"{name}.jpg").exists() else ""
                btn_text = "Early preview" if soon else "View video"
                vt = f"{html.escape(m['name'])}: {label}" + (" (early preview)" if soon else " (demo preview)")
                cells += (f'<td data-l="{label}"><button type="button" class="cell-watch vbtn{" cell-preview" if soon else ""}" data-src="../assets/media/aylanex/{name}.mp4" '
                          f'data-poster="{poster}" data-title="{vt}"><span aria-hidden="true">&#9654;</span> {btn_text}'
                          f'<span class="sr"> – {html.escape(m["name"])}, {label}</span></button></td>')
            else:
                cells += f'<td data-l="{label}"><a class="cell-soon" href="{href}"><span aria-hidden="true">&#9654;</span> Coming soon<span class="sr"> – {html.escape(m["name"])}, {label}</span></a></td>'
        mod_href = f"{m['slug']}/" + ("index.html" if PREVIEW else "")
        tag = ' <em class="soon-tag">Coming soon</em>' if soon else ""
        rows += (f'<tr{" class=row-soon" if soon else ""}><th scope="row"><a href="{mod_href}">{html.escape(m["name"])}</a>{tag}'
                 f'<span>{html.escape(m["tagline"])}</span></th>{cells}</tr>')
    sl_href = "skill-log/" + ("index.html" if PREVIEW else "")
    body = f"""
<section class="section">
  <div class="wrap">
    <div class="prose">
      <p class="lead">Aylanex brings safety, compliance and operational records into one secure online system, so your team works from the same information and you are ready for an audit at any time.</p>
      <p>Choose the modules you need. Each one works on its own and alongside the others, with the same people, departments and sites across them all. Every module has three levels: <strong>My page</strong> for everyone, <strong>Editor</strong> for the people who manage the work, and <strong>Admin</strong> for the people who set it up.</p>
    </div>
  </div>
</section>
<section class="section tight" aria-labelledby="overview-video">
  <div class="wrap">
    <h2 class="group" id="overview-video">Aylanex in two minutes</h2>
    <div class="video-wide">{ay_video("aylanex", "overview", "Aylanex overview", "../")}</div>
  </div>
</section>
<section class="section tight" aria-labelledby="grid">
  <div class="wrap">
    <h2 class="big" id="grid">See each module at every level</h2>
    <p class="center note">Choose a module for its demonstration page, or View video to watch a level here. These are demo previews for now; recordings of the real screens will follow.</p>
    <div class="grid-wrap">
      <table class="module-grid">
        <thead><tr><th scope="col">Module</th>{''.join(f'<th scope="col">{label}</th>' for _, label in LEVELS)}</tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
  </div>
</section>
{two_columns("Included with every module", "Included as standard", PLATFORM_STANDARD, "Options you can set", PLATFORM_OPTIONS, hid="platform")}
<section class="section tight">
  <div class="wrap">
    <div class="panel">
      <h2>Built for trust</h2>
      <p>Hosted on Microsoft Azure in the UK. Built and supported by Solutionised Ltd, a Cyber Essentials certified company.</p>
      <p class="btn-row"><a class="btn" href="https://www.aylanex.com">Visit aylanex.com</a> <a class="btn outline-light" href="{L('contact/', d)}">Ask for a demonstration</a></p>
    </div>
  </div>
</section>
"""
    page("aylanex/", "Aylanex | Safety and compliance software | Solutionised",
         "Aylanex: nine modules for incidents, risk, COSHH, change, compliance, documents, equipment and carbon. Watch each module at every level.",
         body, hero=("Aylanex", "Safety, compliance and operations software"), small=True, player=True,
         jsonld=[app_ld("Aylanex", "Safety, compliance and operations software with modules for incidents, business risks, change, compliance, documents, equipment and carbon.", SITE + "/aylanex/", "BusinessApplication")])
    for m in MODULES:
        module_page(m)
    skill_log_page()

def module_page(m):
    d = 2
    pre = "../" * d
    levels = ""
    for key, label in LEVELS:
        who, pts = m["levels"][key]
        items = "".join(f"<li>{html.escape(x)}</li>" for x in pts)
        levels += (f'<li class="level" id="{key}"><p class="level-tag">{label}</p><h3>{html.escape(who)}</h3>'
                   f'{ay_video(m["slug"], key, m["name"] + ": " + label, pre)}<ul>{items}</ul></li>')
    back = L("aylanex/", d)
    others = "".join(
        f'<li><a href="{pre}aylanex/{o["slug"]}/{"index.html" if PREVIEW else ""}">{html.escape(o["name"])}</a></li>'
        for o in sorted(MODULES + [SKILL_LOG], key=lambda x: x["name"].lower()) if o["slug"] != m["slug"])
    body = f"""
<section class="section">
  <div class="wrap">
    <p class="crumb"><a href="{back}">Aylanex</a> › {html.escape(m["group"])}</p>
    <div class="prose"><p class="lead">{html.escape(m["purpose"])}</p></div>
  </div>
</section>
<section class="section tight" aria-labelledby="levels">
  <div class="wrap">
    <h2 class="big" id="levels">What each person sees</h2>
    <ul class="levels">{levels}</ul>
    <p class="note center mt">Demo previews for now: illustrative screens based on the real pages, with recordings of the real screens to follow. Captions are part of each video.</p>
  </div>
</section>
{two_columns("What it does", "As standard", m["standard"], "Options you can set", m["options"], right_sub="Set up by your administrators to fit how you work.")}
<section class="section tight">
  <div class="wrap">
    <div class="panel">
      <h2>See {html.escape(m["name"])} for yourself</h2>
      <p>Part of Aylanex, hosted on Microsoft Azure in the UK and built by Solutionised Ltd, a Cyber Essentials certified company.</p>
      <p class="btn-row"><a class="btn" href="{L('contact/', d)}">Ask for a demonstration</a> <a class="btn outline-light" href="{back}">All Aylanex modules</a></p>
    </div>
    <nav class="other-mods mt" aria-label="Other modules"><p>Other modules:</p><ul>{others}</ul></nav>
  </div>
</section>
"""
    desc = m["purpose"] if len(m["purpose"]) <= 160 else m["tagline"] + ". Part of Aylanex, UK-hosted safety and compliance software."
    page(f"aylanex/{m['slug']}/", f"{m['name']} | Aylanex"[:60],
         desc,
         body, hero=(html.escape(m["name"]), html.escape(m["tagline"])), small=True,
         jsonld=[crumbs_ld([("Aylanex", SITE + "/aylanex/"), (m["name"], SITE + f"/aylanex/{m['slug']}/")])])

def skill_log_page():
    d = 2
    pts = "".join(f"<li>{html.escape(x)}</li>" for x in SKILL_LOG["points"])
    body = f"""
<section class="section">
  <div class="wrap">
    <p class="crumb"><a href="{L('aylanex/', d)}">Aylanex</a> › Coming soon</p>
    <div class="coming"><h2>Coming soon</h2><p>Skill Log is being built and is not available yet. Ask us to tell you when it is ready.</p></div>
    <div class="prose mt"><p class="lead">{html.escape(SKILL_LOG["purpose"])}</p><ul>{pts}</ul></div>
    <h2 class="group mt" id="preview">Early preview</h2>
    <p class="center note">Drawn from the screens being built. The finished screens may look different.</p>
    <ul class="levels">
      <li class="level" id="my"><p class="level-tag">My page</p><h3>Everyone, for their own training</h3>{ay_video("skill-log", "my", "Skill Log: My page (early preview)", "../../")}</li>
      <li class="level" id="editor"><p class="level-tag">Editor</p><h3>Department managers</h3>{ay_video("skill-log", "editor", "Skill Log: Editor (early preview)", "../../")}</li>
      <li class="level" id="admin"><p class="level-tag">Admin</p><h3>Skill Log administrators</h3>{ay_video("skill-log", "admin", "Skill Log: Admin", "../../")}</li>
    </ul>
    <p class="center mt"><a class="btn navy" href="{L('contact/', d)}">Tell me when it's ready</a></p>
  </div>
</section>
"""
    page("aylanex/skill-log/", "Skill Log (coming soon) | Aylanex",
         "Skill Log, training management for Aylanex, is coming soon. See who must hold what training, and whether it is valid or expiring.",
         body, hero=("Skill Log", "Coming soon"), small=True)

def video_block(title, src, poster, label, shorts=None):
    return f"""
<section class="section tight" aria-labelledby="watch">
  <div class="wrap">
    <h2 class="group" id="watch">{html.escape(title)}</h2>
    <div class="video-frame">
      <video controls preload="metadata" playsinline poster="{poster}" aria-label="{html.escape(label)}">
        <source src="{src}" type="video/mp4">
      </video>
    </div>
    <p class="note center mt">Captions are part of every video, so they work with the sound off.</p>
    {shorts_html(shorts) if shorts else ""}
  </div>
</section>"""

def shorts_html(shorts):
    cards = "".join(
        f'''<li class="short"><div class="video-frame"><video controls preload="none" playsinline poster="{poster}" aria-label="{html.escape(t)}"><source src="{src}" type="video/mp4"></video></div>
        <h3>{html.escape(t)}</h3><p>{html.escape(d)}</p></li>'''
        for t, d, src, poster in shorts)
    return f'<h3 class="shorts-title">Short on time? Watch one area</h3><ul class="shorts">{cards}</ul>'

def deck_block(title, slides, img_prefix):
    out = []
    for i, sl in enumerate(slides, 1):
        pts = "".join(f"<li>{html.escape(x)}</li>" for x in sl.get("points", []))
        img = (f'<img src="{img_prefix}{sl["img"]}" alt="{html.escape(sl.get("alt", sl["title"]))}" loading="lazy" width="1200" height="615">'
               if sl.get("img") else "")
        kind = "slide" + (" with-img" if img else "") + (" title-slide" if sl.get("cover") else "")
        sub = f'<p class="slide-sub">{html.escape(sl["sub"])}</p>' if sl.get("sub") else ""
        out.append(f'<li class="{kind}" aria-roledescription="slide" aria-label="{i} of {len(slides)}">'
                   f'<div class="slide-text"><h3>{html.escape(sl["title"])}</h3>{sub}'
                   + (f"<ul>{pts}</ul>" if pts else "") + f'</div>{img}</li>')
    return f"""
<section class="section tight" aria-labelledby="slides">
  <div class="wrap">
    <h2 class="group" id="slides">{html.escape(title)}</h2>
    <div class="deck" tabindex="0" aria-roledescription="carousel" aria-label="{html.escape(title)}">
      <ul class="deck-track">{''.join(out)}</ul>
      <div class="deck-nav">
        <button type="button" class="deck-prev" aria-label="Previous slide">&#8592;</button>
        <span class="deck-count" aria-live="polite">1 / {len(slides)}</span>
        <button type="button" class="deck-next" aria-label="Next slide">&#8594;</button>
      </div>
    </div>
    <p class="note center mt">Screens show fictional data which does not reflect real accounts.</p>
  </div>
</section>"""

DIARYNEX_SLIDES = [
    {"cover": True, "title": "Diarynex", "sub": "Your diary, bookable online",
     "points": ["Online booking for UK sole traders and small teams", "Built for salons, clinics and service professionals", "A Solutionised Ltd product"]},
    {"title": "Your week at a glance", "img": "screen1.jpg",
     "points": ["Day and week views of every booking", "Add a booking for a customer who calls", "Customers book online 24/7"]},
    {"title": "Today, sorted", "img": "screen2.jpg",
     "points": ["Every booking for the day", "The time, service and who's doing it", "Confirmed and pending at a glance"]},
    {"title": "Every booking in one list", "img": "screen3.jpg",
     "points": ["Find, change or cancel a booking", "Customers can manage their own booking from their confirmation email"]},
    {"title": "Your customers", "img": "screen4.jpg",
     "points": ["Contact details and visit history in one place", "Search by name, email or phone"]},
    {"title": "Hours and closed days", "img": "screen5.jpg",
     "points": ["Set opening hours for each day", "Add closed days, such as holidays"]},
    {"title": "Services", "img": "screen6.jpg",
     "points": ["What customers can book", "Each service has its own length and price"]},
    {"title": "Staff diaries", "img": "screen7.jpg",
     "points": ["Each person has their own diary and hours", "Staff request time off from their phone, and you approve it", "Each person sees only what their role allows"]},
    {"title": "Your booking link", "img": "screen8.jpg",
     "points": ["Copy and share your booking link", "Print the QR code for your window or counter"]},
    {"title": "Payments and reminders",
     "points": ["Card payments go straight to your own Stripe account, with no commission", "Take a deposit, the full price or nothing up front", "Automatic confirmations and reminders by email", "Optional text reminders through your own FireText account"]},
    {"title": "Security you can rely on",
     "points": ["Two-step sign-in, or a passkey with your fingerprint, face or PIN", "Hosted on Microsoft Azure in the UK and protected by Cloudflare", "Solutionised Ltd is Cyber Essentials certified and registered with the ICO"]},
    {"cover": True, "title": "Get started", "sub": "diarynex.com",
     "points": ["Set up your services and hours", "Share your booking link", "Start taking bookings"]},
]

DX_INCLUDED = [
    "24/7 online booking on your own business page",
    "No commission: card payments go straight into your own Stripe account",
    "No double bookings: availability updates in real time, for each person",
    "Booking confirmations, reminders and cancellation emails",
    "Customers add their booking to Google, Apple or Outlook calendars",
    "Customers change or cancel within your rules, with no sign-up needed",
    "A diary for each person, with roles and time-off requests",
    "Free reception logins for front-of-house staff",
    "Your own booking link and QR code",
    "Unlimited bookings on every plan",
    "Works on phone, tablet or computer, and adds to your home screen",
    "Two-step sign-in or passkeys, and hosting in the UK",
]
DX_OPTIONS = [
    ("Buffer times", "Keep time free before an appointment to set up, after it to tidy up or travel, or both. Set them on each service, and choose whether each buffer may start before opening, run past closing or run into a break."),
    ("No-gaps booking", "On the days you choose, once the first booking is in, customers are only offered times right before or right after bookings already made, so you don't end up with short gaps nobody can book. The first appointment of the day can be any free time, your opening time or a set time."),
    ("Text reminders", "Connect your own FireText account to send text reminders as well as the included emails. Diarynex takes no commission from FireText."),
    ("Deposits and payments", "Take a fixed or percentage deposit, the full price or nothing up front. Customers who pay a deposit are shown when the rest is due."),
    ("Cancellation rules", "Set your own cut-off time and refund rules."),
    ("Booking requests", "For services that need a chat first, customers suggest up to three times and you accept or decline."),
]

def dx_columns():
    inc = "".join(f"<li>{html.escape(x)}</li>" for x in DX_INCLUDED)
    opt = "".join(f"<li><strong>{html.escape(t)}</strong><span>{html.escape(d)}</span></li>" for t, d in DX_OPTIONS)
    return f"""
<section class="section tight" aria-labelledby="whats-in">
  <div class="wrap">
    <h2 class="big" id="whats-in">What you get</h2>
    <div class="two-col">
      <div class="col-card">
        <h3>Included as standard</h3>
        <ul class="ticks">{inc}</ul>
      </div>
      <div class="col-card">
        <h3>Built-in options</h3>
        <p class="col-sub">Switch them on when your business needs them.</p>
        <ul class="options">{opt}</ul>
      </div>
    </div>
  </div>
</section>"""

def diarynex():
    DX_COLUMNS = dx_columns()
    d = 1
    feats = [
        ("24/7 online booking", "Customers find you, choose a service and book at any time, from any device."),
        ("No commission", "Card payments go straight into your own Stripe account. Diarynex never takes a cut of what your customers pay."),
        ("Deposits and payments", "Take a fixed or percentage deposit, the full price or nothing up front, with your own cancellation rules."),
        ("Automatic reminders", "Booking confirmations and appointment reminders by email, with optional text reminders through your own FireText account."),
        ("Staff diaries", "Each member of staff has their own diary, sees only what their role allows, and can request time off from their phone."),
        ("Secure sign-in", "Two-step sign-in for every business account, or a passkey with your fingerprint, face or PIN."),
    ]
    items = "".join(f"<li><h3>{t}</h3><p>{x}</p></li>" for t, x in feats)
    body = f"""
<section class="section">
  <div class="wrap">
    <div class="prose">
      <p class="lead">Diarynex makes your diary bookable online. Built for UK sole traders and small teams: salons, clinics and service professionals.</p>
      <p>Customers book appointments 24/7 and manage their own bookings. You manage bookings, staff, payments and customers in one place, from your phone or your computer.</p>
    </div>
  </div>
</section>
{video_block("Diarynex in a minute", "../assets/media/diarynex/diarynex.mp4", "../assets/media/diarynex/poster.jpg", "Diarynex in a minute: a captioned tour of the business app", shorts=[
    ("Bookings", "Your diary, today's list and every booking · 22 seconds", "../assets/media/diarynex/diarynex-bookings.mp4", "../assets/media/diarynex/poster-bookings.jpg"),
    ("Customers and your booking link", "Who books with you, and how they find you · 17 seconds", "../assets/media/diarynex/diarynex-customers.mp4", "../assets/media/diarynex/poster-customers.jpg"),
    ("Setting up", "Opening hours, services and staff · 22 seconds", "../assets/media/diarynex/diarynex-setup.mp4", "../assets/media/diarynex/poster-setup.jpg"),
])}
{DX_COLUMNS}

<section class="section tight">
  <div class="wrap">
    <div class="panel">
      <h2>Ready to get started?</h2>
      <p>Diarynex is a trading name of Solutionised Ltd. Hosted on Microsoft Azure in the UK and protected by Cloudflare.</p>
      <p class="btn-row"><a class="btn" href="https://www.diarynex.com">Visit diarynex.com</a> <a class="btn outline-light" href="mailto:enquiries@diarynex.com">Email enquiries@diarynex.com</a></p>
    </div>
  </div>
</section>
"""
    page("diarynex/", "Diarynex | Online booking for small teams | Solutionised",
         "Diarynex makes your diary bookable online: 24/7 bookings, no commission, reminders and staff diaries, for salons, clinics and service professionals.",
         body, hero=("Diarynex", "Your diary, bookable online"), small=True,
         jsonld=[app_ld("Diarynex", "Online booking for UK sole traders and small teams: 24/7 bookings, no commission on payments, reminders and staff diaries.", SITE + "/diarynex/", "BusinessApplication")])

def security():
    body = f"""
<section class="section">
  <div class="wrap">
    <div class="prose">
      <p class="lead">Solutionised builds security into everything we make, and only says what we can show to be true.</p>
    </div>
  </div>
</section>
<section class="section tight">
  <div class="wrap">
    {trust_list()}
  </div>
</section>
<section class="section tight">
  <div class="wrap prose">
    <h2>Certification and registration</h2>
    <ul>
      <li><strong>Cyber Essentials:</strong> {COMPANY['name']} holds Cyber Essentials certification, certificate {COMPANY['ce_cert']}, issued 25 November 2026. It is renewed every year.</li>
      <li><strong>Information Commissioner's Office:</strong> registration {COMPANY['ico']}. You can check it on the ICO's public register.</li>
    </ul>
    <h2>Where your data is kept</h2>
    <p>Aylanex and Diarynex store customer data on Microsoft Azure in the UK South region. Our websites are protected by Cloudflare.</p>
    <h2>Product security pages</h2>
    <ul>
      <li><a href="https://app.diarynex.com/security">Diarynex security</a></li>
      <li><a href="https://www.aylanex.com">Aylanex</a> (ask us for our security and compliance pack)</li>
    </ul>
    <h2>Reporting a security issue</h2>
    <p>If you think you have found a security problem in any Solutionised website or product, please email <a href="mailto:{COMPANY['email']}">{COMPANY['email']}</a> with "Security" in the subject. Our <a href="../.well-known/security.txt">security.txt</a> has the details.</p>
  </div>
</section>
"""
    page("security/", "Trust and security | Solutionised",
         "Cyber Essentials certified, registered with the ICO, UK hosting on Microsoft Azure and protected by Cloudflare: how Solutionised keeps your data safe.",
         body, hero=("Trust & security", "How we keep your data safe"), small=True)

def about():
    body = f"""
<section class="section">
  <div class="wrap prose">
    <p class="lead">Solutionised Ltd is a software company registered in Scotland and based in Aberdeenshire.</p>
    <p>We build software products that solve everyday operational problems, and we run them ourselves: development, hosting, security and support all sit with one UK team.</p>
    <h2>What we make</h2>
    <ul>
      <li><a href="{L('aylanex/', 1)}">Aylanex</a>: safety, compliance and operations software for organisations.</li>
      <li><a href="{L('diarynex/', 1)}">Diarynex</a>: online booking for UK sole traders and small teams.</li>
    </ul>
    <h2>How we work</h2>
    <ul>
      <li><strong>Close to our customers.</strong> As a small team we know our customers and build what they need.</li>
      <li><strong>Secure by default.</strong> UK hosting, Cloudflare protection, secure sign-in and Cyber Essentials certification.</li>
      <li><strong>Honest.</strong> We only claim what we can show, and we explain things in plain English.</li>
    </ul>
    <p>Our registration and company details are on the <a href="{L('company/', 1)}">Company information</a> page.</p>
  </div>
</section>
"""
    page("about/", "About Solutionised | Scottish software company",
         "Solutionised Ltd is a software company registered in Scotland and based in Aberdeenshire, building Aylanex and Diarynex.",
         body, hero=("About Solutionised", "Software solved, from Aberdeenshire"), small=True)

def contact():
    body = f"""
<section class="section">
  <div class="wrap">
    <div class="contact-box">
      <p class="lead">We'd be glad to hear from you, whether it's about Aylanex, Diarynex or a project of your own.</p>
      <dl>
        <dt>Email</dt>
        <dd><a href="mailto:{COMPANY['email']}">{COMPANY['email']}</a></dd>
        <dt>Company details</dt>
        <dd><a href="{L('company/', 1)}">Company information</a></dd>
        <dt>Product sites</dt>
        <dd><a href="https://www.aylanex.com">aylanex.com</a> · <a href="https://www.diarynex.com">diarynex.com</a></dd>
      </dl>
      <p class="note">Already a Diarynex or Aylanex customer? Use the help and contact options inside the product for the fastest answer.</p>
    </div>
  </div>
</section>
"""
    page("contact/", "Contact Solutionised",
         "Contact Solutionised Ltd about Aylanex, Diarynex or a software project.",
         body, hero=("Contact Us", None), small=True)

LEGAL_DESC = {
    "privacy/": "How Solutionised Ltd handles personal data on solutionised.com: what we collect, why, who we share it with and your rights.",
    "cookies/": "The solutionised.com website sets no cookies and uses no advertising, tracking or analytics cookies.",
    "terms/": "The terms of use for the solutionised.com website, run by Solutionised Ltd, a company registered in Scotland.",
    "accessibility/": "How the solutionised.com website is built to be usable by everyone, and how to tell us if something is hard to use.",
}

def legal(path, title, h1, paras):
    body = f'<section class="section"><div class="wrap prose">{paras}</div></section>'
    page(path, f"{title} | Solutionised", LEGAL_DESC.get(path, f"{title} for the Solutionised website."), body, hero=(h1, None), small=True)

def legal_pages():
    e = COMPANY["email"]
    legal("privacy/", "Privacy notice", "Privacy notice", f"""
<p class="note">Draft for review, December 2026. This notice covers the solutionised.com website only. Aylanex and Diarynex have their own privacy notices.</p>
<h2>Who we are</h2>
<p>{COMPANY['name']} ("we") is the data controller for this website. Company number {COMPANY['number']}, registered office {COMPANY['office']}. ICO registration {COMPANY['ico']}. Contact: <a href="mailto:{e}">{e}</a>.</p>
<h2>What we collect</h2>
<ul>
<li><strong>When you email us:</strong> your name, email address and anything you include in your message. We use it to reply, and keep it for up to two years unless you become a customer.</li>
<li><strong>When you visit:</strong> our hosting and security providers (Microsoft Azure and Cloudflare) process technical information such as your IP address and browser type, to deliver the site and protect it from attacks. We see only anonymous visit totals.</li>
</ul>
<p>This website sets no cookies and uses no advertising or tracking.</p>
<h2>Our lawful basis</h2>
<p>Legitimate interests: replying to enquiries, and keeping the website secure.</p>
<h2>Who we share it with</h2>
<p>Only our service providers (Microsoft and Cloudflare, and our email provider), under contracts that protect your data. We never sell personal data.</p>
<h2>How we keep your data safe</h2>
<p>Data is hosted on Microsoft Azure in the UK, the website is protected by Cloudflare, and {COMPANY['name']} is Cyber Essentials certified. Read more on our <a href="{L('security/', 1)}">Trust &amp; security</a> page.</p>
<h2>Your rights</h2>
<p>You can ask for a copy of your data, or ask us to correct or delete it, or object to how we use it. Email <a href="mailto:{e}">{e}</a>. You can also complain to the Information Commissioner's Office at ico.org.uk.</p>
""")
    legal("cookies/", "Cookies", "Cookies", """
<p class="lead">This website sets no cookies.</p>
<p>We don't use advertising, tracking or analytics cookies, so there is nothing to accept or decline. Cloudflare, which protects the site, may set a strictly necessary security cookie if it needs to check that a visitor is not a harmful bot.</p>
<p>Aylanex and Diarynex have their own cookie statements, available in each product.</p>
""")
    legal("terms/", "Website terms", "Website terms", f"""
<p class="note">Draft for review, December 2026.</p>
<p>This website is run by {COMPANY['name']}, registered in Scotland, company number {COMPANY['number']}.</p>
<ul>
<li>The information here is general. Each product's own terms apply when you use Aylanex or Diarynex.</li>
<li>We try to keep this site accurate and available but cannot promise it will always be.</li>
<li>The content, names and logos on this site belong to {COMPANY['name']}. Please don't copy them without permission.</li>
<li>Links to other sites are for convenience. We are not responsible for their content.</li>
<li>These terms are governed by the law of Scotland.</li>
</ul>
""")
    legal("accessibility/", "Accessibility", "Accessibility", f"""
<p>We want everyone to be able to use this website. It is built to meet the Web Content Accessibility Guidelines (WCAG) 2.2 at level AA: it works with a keyboard and screen readers, text can be enlarged, and colours have strong contrast.</p>
<p>If anything is hard to use, please tell us at <a href="mailto:{e}">{e}</a> and we will fix it or get you the information another way.</p>
""")

def company():
    body = f"""
<section class="section">
  <div class="wrap">
    <div class="contact-box">
      <dl>
        <dt>Company name</dt><dd>{COMPANY['name']}</dd>
        <dt>Registered in</dt><dd>Scotland</dd>
        <dt>Company number</dt><dd><a href="https://find-and-update.company-information.service.gov.uk/company/{COMPANY['number']}">{COMPANY['number']}</a></dd>
        <dt>Registered office</dt><dd>{COMPANY['office'].replace(', ', '<br>')}</dd>
        <dt>Data protection</dt><dd>Registered with the Information Commissioner's Office, {COMPANY['ico']}</dd>
        <dt>Cyber Essentials</dt><dd>Certificate {COMPANY['ce_cert']}, issued 25 November 2026</dd>
        <dt>Products</dt><dd>Aylanex and Diarynex are products of {COMPANY['name']}. Diarynex is a trading name of {COMPANY['name']}.</dd>
        <dt>Email</dt><dd><a href="mailto:{COMPANY['email']}">{COMPANY['email']}</a></dd>
      </dl>
    </div>
  </div>
</section>
"""
    page("company/", "Company information | Solutionised",
         "Solutionised Ltd company information: registered in Scotland, company number, registered office and registrations.",
         body, hero=("Company information", None), small=True)

def notfound():
    body = f"""
<section class="section"><div class="wrap prose center">
<p class="lead">Sorry, that page isn't here. Some pages moved when we updated the site.</p>
<p><a class="btn navy" href="/">Go to the home page</a></p>
<p><a href="/aylanex/">Aylanex</a> · <a href="/diarynex/">Diarynex</a> · <a href="/contact/">Contact</a></p>
</div></section>"""
    page("404", "Page not found | Solutionised", "This page could not be found.", body, hero=("Page not found", None), small=True)

# ---------- config and extras ----------
REDIRECTS = [
    ("/Home*", "/"),
    ("/PRISMA-Security-Compliance*", "/security/"),
    ("/PRISMA*", "/aylanex/"),
    ("/Incident-Management-System*", "/aylanex/incident-management/"),
    ("/ScheduleBookerPro*", "/diarynex/"),
    ("/Find-Your-Solution*", "/"),
    ("/Contact-Us*", "/contact/"),
    ("/AEROS*", "/"), ("/DocuFirm*", "/"), ("/MediTrackPro*", "/"),
    ("/TravelCompanionPro*", "/"), ("/PhotoSharePro*", "/"),
    ("/index.php", "/"),
]

def config():
    csp = ("default-src 'self'; img-src 'self' data:; style-src 'self'; font-src 'self'; "
           "script-src 'self' https://static.cloudflareinsights.com; connect-src 'self' https://cloudflareinsights.com; "
           "frame-ancestors 'none'; base-uri 'self'; form-action 'self'; object-src 'none'; upgrade-insecure-requests")
    cfg = {
        "routes": [{"route": src, "redirect": dst, "statusCode": 301} for src, dst in REDIRECTS] + [
            {"route": "/assets/fonts/*", "headers": {"Cache-Control": "public, max-age=31536000, immutable"}},
            {"route": "/assets/*", "headers": {"Cache-Control": "public, max-age=86400"}},
        ],
        "responseOverrides": {"404": {"rewrite": "/404.html", "statusCode": 404}},
        "globalHeaders": {
            "Content-Security-Policy": csp,
            "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
            "X-Content-Type-Options": "nosniff",
            "X-Frame-Options": "DENY",
            "Referrer-Policy": "strict-origin-when-cross-origin",
            "Permissions-Policy": "camera=(), microphone=(), geolocation=(), payment=()",
            "Cross-Origin-Opener-Policy": "same-origin",
        },
        "mimeTypes": {".txt": "text/plain; charset=utf-8", ".woff2": "font/woff2"},
    }
    (OUT / "staticwebapp.config.json").write_text(json.dumps(cfg, indent=2) + "\n")
    pages = ["", "aylanex/"] + [f"aylanex/{m['slug']}/" for m in MODULES] + ["aylanex/skill-log/", "diarynex/", "security/", "about/", "contact/", "company/", "privacy/", "cookies/", "terms/", "accessibility/"]
    today = "2026-12-20"
    urls = "".join(f"  <url><loc>{SITE}/{p}</loc><lastmod>{today}</lastmod></url>\n" for p in pages)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    wk = OUT / ".well-known"; wk.mkdir(exist_ok=True)
    (wk / "security.txt").write_text(
        f"Contact: mailto:{COMPANY['email']}\nExpires: 2027-12-01T00:00:00.000Z\nPreferred-Languages: en\n"
        f"Canonical: {SITE}/.well-known/security.txt\nPolicy: {SITE}/security/\n")

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    if PREVIEW:
        import shutil
        src = ROOT / "assets"
        if (OUT / "assets").exists():
            shutil.rmtree(OUT / "assets")
        shutil.copytree(src, OUT / "assets")
    home(); aylanex(); diarynex(); security(); about(); contact(); company(); legal_pages(); notfound(); config()
    print("built", OUT)
