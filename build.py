#!/usr/bin/env python3
"""Generate the Vudia vendor site from data/site.json. No dependencies.

Run from the repository root:  python build.py
Writes: index.html, about/, apps/<slug>/, 404.html, robots.txt, sitemap.xml, llms.txt
"""
import datetime
import html
import json
import pathlib

# Google Analytics 4 measurement ID (property vudia.site, added 2026-11-24).
GA_ID = "G-HLG2699H0J"

ROOT = pathlib.Path(__file__).resolve().parent
SITE = json.loads((ROOT / "data" / "site.json").read_text(encoding="utf-8"))
BASE = SITE["url"].rstrip("/")
BRAND_MARK = "/assets/favicon.svg?v=3"
# Link preview picture for pages without their own (1200x630, made 2026-12-22).
DEFAULT_OG = "/assets/og/vudia.png"
DEFAULT_OG_ALT = "Vudia – apps for Jira and Confluence"
TODAY = datetime.date.today().isoformat()

# "Ask a question" form on the Vudia Support portal (request type 2). Its field
# "Which app is it about?" (customfield_10181) is prefilled from the URL with the
# option id below (added 2026-12-26; new app = new option in that field first).
ASK_URL = "https://vudia.atlassian.net/servicedesk/customer/portal/1/create/2"
ASK_APP_OPTION = {
    "poker-for-jira": "10022", "smart-defaults": "10024", "cost-tracker-for-jira": "10020",
    "crm-for-jira": "10021", "sumgrid": "10025", "spaceprint": "10027",
}

# Same bots as planning-poker.vudia.site/robots.txt (checked 2026-11-22).
BOTS = [
    "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot",
    "Claude-User", "PerplexityBot", "Perplexity-User", "Google-Extended",
    "Applebot-Extended", "Bingbot", "*",
]


def e(text):
    return html.escape(text, quote=True)


def jsonld(obj):
    return json.dumps(obj, ensure_ascii=False, indent=1).replace("</", "<\\/")


def org():
    return {
        "@type": "Organization",
        "name": SITE["name"],
        "url": BASE + "/",
        "email": SITE["email"],
        "description": SITE["about"][0],
    }


def layout(title, description, path, body, blocks, og_type="website", image=None, image_alt="", hero=""):
    canonical = BASE + path
    img_meta = ""
    if not image:
        image, image_alt = DEFAULT_OG, DEFAULT_OG_ALT
    if image:
        img_meta = (f'<meta property="og:image" content="{BASE}{image}">\n<meta property="og:image:alt" content="{e(image_alt)}">\n'
                    f'<meta name="twitter:image" content="{BASE}{image}">\n<meta name="twitter:image:alt" content="{e(image_alt)}">\n')
    scripts = "\n".join(
        '<script type="application/ld+json">\n%s\n</script>' % jsonld(dict({"@context": "https://schema.org"}, **b))
        for b in blocks
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="{e(SITE['name'])}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
{img_meta}
<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48 64x64">
<link rel="icon" type="image/svg+xml" href="{BRAND_MARK}" sizes="any">
<link rel="preload" href="/assets/fonts/figtree-latin-wght.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css?v=49">
{scripts}
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', '{GA_ID}');
</script>
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<header class="site"><div class="wrap">
<a class="brand" href="/"><img class="mark" src="{BRAND_MARK}" alt="" width="26" height="26">{e(SITE['name'])}</a>
<nav class="main" aria-label="Main"><a href="/#apps">Apps</a><a href="/about/">About us</a><a href="/blog/">Blog</a><a class="cta" href="{e(SITE['marketplaceVendor'])}">Atlassian Marketplace <span aria-hidden="true">&#8599;</span></a></nav>
</div></header>
<main id="content">
{hero}<div class="wrap">
{body}
</div></main>
{footer()}
<script>
(function () {{
  var h = document.querySelector("header.site");
  function f() {{ h.classList.toggle("scrolled", window.scrollY > 8); }}
  window.addEventListener("scroll", f, {{ passive: true }}); f();
}})();
</script>
</body>
</html>
"""


def footer():
    apps = "".join(f'<li><a href="{app_url(a)}">{e(a["name"])}</a></li>' for a in SITE["apps"])
    return f"""<footer class="site"><div class="wrap">
<div class="foot-grid">
<div class="foot-brand"><a class="brand" href="/"><img class="mark" src="{BRAND_MARK}" alt="" width="26" height="26">{e(SITE['name'])}</a>
<p>{e(SITE['about'][0])}</p>
<p><a class="button light small" href="{e(SITE['marketplaceVendor'])}">Atlassian Marketplace <span aria-hidden="true">&#8599;</span></a></p></div>
<nav aria-label="Apps"><h2>Apps</h2><ul>{apps}</ul></nav>
<nav aria-label="Company"><h2>Company</h2><ul><li><a href="/about/">About us</a></li><li><a href="/blog/">Blog</a></li><li><a href="{e(SITE['marketplaceVendor'])}">Vudia on the Atlassian Marketplace</a></li></ul></nav>
<nav aria-label="Support"><h2>Support</h2><ul><li><a href="mailto:{e(SITE['email'])}">{e(SITE['email'])}</a></li><li><a href="/about/#policies">Privacy and security policies</a></li><li><a href="mailto:{e(SITE['securityEmail'])}">Report a security issue</a></li></ul></nav>
</div>
<p class="foot-copy">&copy; {datetime.date.today().year} {e(SITE['name'])}</p>
</div></footer>"""


def write(rel, text):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")


def ask_button(a):
    opt = ASK_APP_OPTION.get(a["slug"])
    if not opt:
        return ""
    return f'<p class="qa-ask"><a class="button" href="{ASK_URL}?customfield_10181={opt}">Ask a question</a></p>\n'


def app_url(a):
    return f"/apps/{a['slug']}/"


def logo(a, cls="logo"):
    return f'<img class="{cls}" src="/assets/logos/{a["slug"]}.png" alt="" width="144" height="144">'


def hero_title(text):
    """Highlight the product names at the end of the homepage headline."""
    words = text.rsplit(" ", 3)
    if len(words) < 4:
        return e(text)
    return f"{e(words[0])} <em>{e(' '.join(words[1:]))}</em>"


def app_summary():
    return "estimation, default values, project cost, CRM, pivot tables and reusable space templates"


def home():
    cards_by_platform = {}
    for a in SITE["apps"]:
        platform = a.get("platform", "Jira")
        cards_by_platform.setdefault(platform, []).append(
            f"""<article class="card" style="--hover: linear-gradient(135deg, {a['hover'][0]} 0%, {a['hover'][1]} 55%, {a['hover'][2]} 100%)">
<div class="card-head">{logo(a)}<h3><a href="{app_url(a)}">{e(a['name'])}</a></h3></div>
<p>{e(a['tagline'])}.</p>
<p class="acard-actions"><a class="mini" href="{app_url(a)}">Explore app</a><a class="plain" href="{e(a['listing'])}">Marketplace</a></p>
</article>"""
        )
    platforms = list(cards_by_platform)
    tabs = "".join(
        f'<button type="button" role="tab" class="tab" data-tab="{e(p.lower())}" aria-selected="{"true" if n == 0 else "false"}">for {e(p)}</button>'
        for n, p in enumerate(platforms)
    )
    app_sections = f"""<section class="apps-switch" aria-labelledby="apps-title">
<h2 id="apps-title" class="big center">Our apps</h2>
<div class="tabs" role="tablist" aria-label="Platform">{tabs}</div>
""" + "\n".join(
        f"""<div class="panel" id="panel-{e(p.lower())}" data-panel="{e(p.lower())}">
<h3 class="sr">Apps for {e(p)}</h3>
<div class="grid">
{chr(10).join(cards_by_platform[p])}
</div>
</div>"""
        for p in platforms
    ) + """
</section>
<script>
(function () {
  var tabs = document.querySelectorAll(".tab"), panels = document.querySelectorAll(".panel");
  if (!tabs.length) return;
  document.documentElement.classList.add("js");
  function show(name) {
    tabs.forEach(function (t) { t.setAttribute("aria-selected", t.dataset.tab === name ? "true" : "false"); });
    panels.forEach(function (p) { p.hidden = p.dataset.panel !== name; });
  }
  tabs.forEach(function (t) { t.addEventListener("click", function () { show(t.dataset.tab); }); });
  show(tabs[0].dataset.tab);
})();
</script>"""
    body = f"""<section class="hero">
<p class="eyebrow">Apps for Jira and Confluence Cloud</p>
<h1>{hero_title(SITE['tagline'])}</h1>
<p class="lead">Planning poker, project cost, CRM, pivot tables and more – focused apps that do one job well and are easy to set up.</p>
</section>
<div id="apps">
{app_sections}
</div>
<section class="discover inline"><div class="discover-in"><div class="section-head"><h2>Latest guides</h2><a class="mini" href="/blog/">All articles <span aria-hidden="true">&rarr;</span></a></div><div class="rel-grid">{rel_cards(sorted(own_posts(), key=lambda p: p["date"], reverse=True)[:6])}</div></div></section>
<section class="about-home">
<h2>About Vudia</h2>
<p>{e(SITE['about'][1])}</p>
<p>{e(SITE['about'][2])} Write to <a href="mailto:{e(SITE['email'])}">{e(SITE['email'])}</a>.</p>
<p><a class="button secondary" href="/about/">More about Vudia</a></p>
</section>"""
    title = "Vudia – Apps for Jira and Confluence on the Atlassian Marketplace"
    desc = f"{SITE['about'][0]} Explore apps for {app_summary()}."
    blocks = [
        org(),
        {"@type": "WebSite", "name": SITE["name"], "url": BASE + "/", "description": desc},
    ]
    write("index.html", layout(title, desc, "/", body, blocks))


def about():
    apps = "\n".join(
        f'<li><a href="{app_url(a)}">{e(a["name"])}</a>: {e(a["tagline"])}.</li>' for a in SITE["apps"]
    )
    policies = "\n".join(
        f'<li>{e(a["name"])}: <a href="{e(a["privacy"])}">privacy policy</a>, <a href="{e(a["security"])}">security policy</a></li>'
        for a in SITE["apps"]
    )
    paras = "\n".join(f"<p>{e(t)}</p>" for t in SITE["about"])
    body = f"""<h1>About Vudia</h1>
{paras}
<h2>Our apps</h2>
<ul class="plain">
{apps}
</ul>
<h2>Contact</h2>
<p>Support and feedback: <a href="mailto:{e(SITE['email'])}">{e(SITE['email'])}</a>. Hours: {e(SITE['hours'])}.</p>
<p>To report a security issue: <a href="mailto:{e(SITE['securityEmail'])}">{e(SITE['securityEmail'])}</a>.</p>
<h2 id="policies">Policies</h2>
<ul class="plain">
{policies}
</ul>
<p class="muted">Vudia on the <a href="{e(SITE['marketplaceVendor'])}">Atlassian Marketplace</a>.</p>"""
    title = "About Vudia – contact, apps and policies"
    desc = f"{SITE['about'][0]} Contact, security contact and the privacy and security policy of every app."
    blocks = [
        org(),
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": SITE["name"], "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "About", "item": BASE + "/about/"},
        ]},
    ]
    write("about/index.html", layout(title, desc, "/about/", body, blocks))


ICONS = {
    "stack": '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 3 8l9 5 9-5-9-5Z"/><path d="m3 13 9 5 9-5"/></svg>',
    "link": '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>',
    "chart": '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20V10"/><path d="M10 20V4"/><path d="M16 20v-7"/><path d="M22 20H2"/></svg>',
}


def app_landing(a):
    """Marketing-style page for an app that has a "landing" block in site.json."""
    L = a["landing"]
    platform = a.get("platform", "Jira")
    short = a.get("shortName", a["name"])
    hero = f"""<section class="hero app-hero">
<div class="wrap">
<p class="eyebrow">App for {e(platform)} Cloud &middot; by {e(SITE['name'])}</p>
<h1 class="giant">{e(short)}</h1>
<p class="hero-sub">{e(L['heroTitle'])}</p>
</div>
<figure class="hero-shot"><img src="{e(L['heroImage'])}" alt="{e(L['heroAlt'])}" width="864" height="339"></figure>
</section>"""
    why = "\n".join(
        f'<div class="why-card"><span class="why-icon">{ICONS[w["icon"]]}</span><h3>{e(w["title"])}</h3><p>{e(w["text"])}</p></div>' for w in L["why"]
    )
    slides = "\n".join(
        f'<figure class="slide"><span class="frame"><img src="{e(g["image"])}" alt="{e(g["alt"])}" loading="lazy"></span><figcaption><h3>{e(g["title"])}</h3><p>{e(g["text"])}</p></figcaption></figure>'
        for g in L["gallery"]
    )
    uses = "\n".join(
        f'<div class="use u{i + 1}"><span class="n">{i + 1:02d}</span><h3>{e(u["title"])}</h3><p>{e(u["text"])}</p></div>'
        for i, u in enumerate(a.get("useCases", []))
    )
    faq = "\n".join(f'<details class="qa"><summary>{e(f["q"])}</summary><p>{e(f["a"])}</p></details>' for f in a.get("faq", []))
    body = f"""<div class="lead-block">
<p class="lead-big">{e(L['intro'])}</p>
<p class="lead-actions"><a class="button" href="{e(a['listing'])}">Start free trial</a><a class="button secondary" href="{e(a['docsHome'])}">Documentation</a></p>
</div>
<section class="band">
<h2 class="big">{e(L['whyTitle'])}</h2>
<div class="why">
{why}
</div>
</section>
<section class="band">
<h2 class="big">{e(L['solutionTitle'])}</h2>
<p class="lead">{e(L['solutionIntro'])}</p>
<div class="carousel-wrap">
<div class="carousel" id="carousel" tabindex="0" aria-label="Screenshots">
{slides}
</div>
<div class="carousel-nav"><button type="button" id="prev" aria-label="Previous screenshot">&larr;</button><button type="button" id="next" aria-label="Next screenshot">&rarr;</button></div>
</div>
</section>
<section class="band">
<h2 class="big">What you can do with {e(a['name'])}</h2>
<div class="uses">
{uses}
</div>
</section>
{app_guides(a)}<section class="band">
<h2 class="big">Questions and answers</h2>
<div class="qas">
{faq}
</div>
{ask_button(a)}</section>
<section class="cta-block">
<h2>{e(L['ctaTitle'])}</h2>
<p>{e(L['ctaText'])}</p>
<p><a class="button light" href="{e(a['listing'])}">Start free trial</a><a class="button glass" href="{e(a['docsHome'])}">Documentation</a></p>
</section>
<p class="landing-foot">User guide and troubleshooting on the <a href="{e(a['docsHome'])}">{e(short)} documentation site</a>. Questions: <a href="mailto:{e(SITE['email'])}">{e(SITE['email'])}</a>. Security issues: <a href="mailto:{e(SITE['securityEmail'])}">{e(SITE['securityEmail'])}</a>.</p>
<script>
(function () {{
  var c = document.getElementById("carousel"); if (!c) return;
  function step(d) {{ var s = c.querySelector(".slide"); c.scrollBy({{ left: d * (s.getBoundingClientRect().width + parseFloat(getComputedStyle(c).columnGap || 24)), behavior: "smooth" }}); }}
  var pv = document.getElementById("prev"), nx = document.getElementById("next");
  function edges() {{ pv.hidden = c.scrollLeft < 8; nx.hidden = c.scrollLeft + c.clientWidth >= c.scrollWidth - 8; }}
  pv.addEventListener("click", function () {{ step(-1); }});
  nx.addEventListener("click", function () {{ step(1); }});
  c.addEventListener("scroll", edges, {{ passive: true }}); window.addEventListener("resize", edges); edges();
  c.addEventListener("keydown", function (ev) {{ if (ev.key === "ArrowRight") step(1); if (ev.key === "ArrowLeft") step(-1); }});
}})();
</script>"""
    return hero, body


def app_page(a):
    platform = a.get("platform", "Jira")
    facts = "\n".join(f"<li>{e(f)}</li>" for f in a["facts"])
    aka = ""
    if a["alsoKnownAs"]:
        aka = f"<li>Also called: {e(', '.join(a['alsoKnownAs']))}</li>\n"
    docs = "\n".join(
        f'<div><dt><a href="{e(d["url"])}">{e(d["title"])}</a></dt><dd>{e(d["desc"])}</dd></div>'
        for d in a["docPages"]
    )
    shot = ""
    if a.get("image"):
        shot = f'<figure class="shot"><img src="{e(a["image"])}" alt="{e(a.get("imageAlt", ""))}" loading="lazy"></figure>\n'
    uses = ""
    if a.get("useCases"):
        items = "\n".join(f"<li><strong>{e(u['title'])}.</strong> {e(u['text'])}</li>" for u in a["useCases"])
        uses = f"<h2>What you can do with {e(a['name'])}</h2>\n<ul class=\"plain\">\n{items}\n</ul>\n"
    faq = ""
    if a.get("faq"):
        items = "\n".join(f"<div><dt>{e(f['q'])}</dt><dd>{e(f['a'])}</dd></div>" for f in a["faq"])
        faq = f"<h2>Questions and answers</h2>\n<dl class=\"faq\">\n{items}\n</dl>\n{ask_button(a)}"
    body = f"""<p class="crumbs"><a href="/">{e(SITE['name'])}</a> / <a href="/#apps">Apps</a> / {e(a['name'])}</p>
<div class="app-head">{logo(a, "logo lg")}<div><p class="eyebrow">App for {e(platform)} Cloud</p><h1>{e(a['name'])}</h1></div></div>
<p class="lead">{e(a['tagline'])}.</p>
{shot}<p>{e(a['description'])}</p>
<p><a class="button" href="{e(a['listing'])}">View on Atlassian Marketplace</a><a class="button secondary" href="{e(a['docsHome'])}">Documentation</a></p>
{uses}{app_guides(a)}<h2>At a glance</h2>
<ul class="plain">
{aka}{facts}
</ul>
<p class="muted">Pricing for larger teams is shown on the Marketplace listing.</p>
{faq}<h2>Documentation</h2>
<dl class="docs">
{docs}
</dl>
<h2>Policies</h2>
<ul class="plain">
<li><a href="{e(a['privacy'])}">Privacy policy</a></li>
<li><a href="{e(a['security'])}">Security policy</a></li>
</ul>
<h2>Questions</h2>
<p>Write to <a href="mailto:{e(SITE['email'])}">{e(SITE['email'])}</a>. To report a security issue: <a href="mailto:{e(SITE['securityEmail'])}">{e(SITE['securityEmail'])}</a>.</p>"""
    hero_html = ""
    if a.get("landing"):
        hero_html, body = app_landing(a)
    title = a.get("seoTitle") or f"{a['name']} – {SITE['name']}"
    desc = a["tagline"] + "."
    app_ld = {
        "@type": "SoftwareApplication",
        "name": a["name"],
        "description": a["description"],
        "applicationCategory": "BusinessApplication",
        "applicationSuite": platform,
        "operatingSystem": f"{platform} Cloud (Atlassian Forge)",
        "url": a["listing"],
        "publisher": {"@type": "Organization", "name": SITE["name"], "url": BASE + "/", "email": SITE["email"]},
    }
    if a.get("image"):
        app_ld["image"] = BASE + a["image"]
        app_ld["screenshot"] = {"@type": "ImageObject", "url": BASE + a["image"], "caption": a.get("imageAlt", "")}
    if a["alsoKnownAs"]:
        app_ld["alternateName"] = a["alsoKnownAs"]
    blocks = [
        org(),
        app_ld,
    ] + ([{"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in a["faq"]
    ]}] if a.get("faq") else []) + [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": SITE["name"], "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Apps", "item": BASE + "/#apps"},
            {"@type": "ListItem", "position": 3, "name": a["name"], "item": BASE + app_url(a)},
        ]},
    ]
    write(f"apps/{a['slug']}/index.html", layout(title, desc, app_url(a), body, blocks, image=a.get("image"), image_alt=a.get("imageAlt", ""), hero=hero_html))


def redirects():
    """Stub pages for renamed app slugs: GitHub Pages has no server redirects."""
    for a in SITE["apps"]:
        for old in a.get("redirectFrom", []):
            target = BASE + app_url(a)
            write(f"apps/{old}/index.html", f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{e(a['name'])} – {e(SITE['name'])}</title>
<link rel="canonical" href="{target}">
<meta http-equiv="refresh" content="0; url={target}">
<meta name="robots" content="noindex">
</head>
<body><p>This page moved to <a href="{target}">{e(a['name'])}</a>.</p></body>
</html>
""")


def blog():
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    def nice(d):
        y, m, dd = d.split("-")
        return f"{months[int(m) - 1]} {int(dd)}, {y}"
    by_name = {a["name"]: a for a in SITE["apps"]}

    def href(post):
        return post.get("url") or post["path"]

    def rel(post):
        return "" if post.get("path") else ' rel="noopener"'

    def cover(post):
        a = by_name.get(post["app"])
        grad = a["hover"] if a else ["#4a2fe0", "#6d4aff", "#2dd4bf"]
        mark = f'<span class="cover-logo">{logo(a)}</span>' if a else ""
        if post.get("cover"):
            return f'<span class="cover has-art"><img src="{e(post["cover"])}" alt="" width="800" height="450" loading="lazy"></span>'
        return f'<span class="cover" style="--hover: linear-gradient(135deg, {grad[0]} 0%, {grad[1]} 55%, {grad[2]} 100%)">{mark}</span>'

    def card(post, featured=False):
        a = by_name.get(post["app"])
        short = a.get("shortName") or a["name"].split(":")[0].replace(" for Jira", "") if a else post["app"]
        cls = "post feature" if featured else "post"
        return f"""<article class="{cls}" data-app="{e(post['app'])}">
<a class="cover-link" href="{e(href(post))}"{rel(post)} tabindex="-1" aria-hidden="true">{cover(post)}</a>
<div class="post-body">
<p class="post-meta"><span class="chip">{e(short)}</span><span>{e(nice(post['date']))}</span></p>
<h2 class="post-title"><a href="{e(href(post))}"{rel(post)}>{e(post['title'])}</a></h2>
<p class="muted">{"Guide on vudia.site" if post.get("path") else "Article on the Atlassian Community"}</p>
<p><a class="mini" href="{e(href(post))}"{rel(post)}>Read more</a></p>
</div>
</article>"""

    posts = SITE["blog"]
    apps_used = []
    for p in posts:
        if p["app"] not in apps_used:
            apps_used.append(p["app"])
    def label(n):
        a = by_name.get(n)
        return (a.get("shortName") or a["name"].split(":")[0].replace(" for Jira", "")) if a else n
    filters = '<button type="button" class="pill" data-filter="" aria-pressed="true">All posts</button>' + "".join(
        f'<button type="button" class="pill" data-filter="{e(n)}" aria-pressed="false">{e(label(n))}</button>' for n in apps_used
    )
    grid = "\n".join(card(p) for p in posts[1:])
    hero = """<section class="hero">
<h1>Blog</h1>
<p class="lead">Practical guides for Jira teams: project cost, estimation, pivot reports and customer records.</p>
</section>"""
    body = f"""{hero}
<div class="pills" role="group" aria-label="Filter posts">{filters}</div>
<div class="blog-list">
{card(posts[0], True)}
<div class="post-grid">
{grid}
</div>
</div>
<script>
(function () {{
  var pills = document.querySelectorAll(".pill"), posts = document.querySelectorAll(".post");
  pills.forEach(function (p) {{
    p.addEventListener("click", function () {{
      pills.forEach(function (q) {{ q.setAttribute("aria-pressed", q === p ? "true" : "false"); }});
      posts.forEach(function (x) {{ x.hidden = !!p.dataset.filter && x.dataset.app !== p.dataset.filter; }});
    }});
  }});
}})();
</script>"""
    title = "Blog – practical guides for Jira teams – Vudia"
    desc = "Practical guides for Jira teams on project cost, planning poker, pivot reports and CRM, published on the Atlassian Community."
    blocks = [
        org(),
        {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": b.get("url") or BASE + b["path"], "name": b["title"]} for i, b in enumerate(SITE["blog"])
        ]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": SITE["name"], "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": BASE + "/blog/"},
        ]},
    ]
    write("blog/index.html", layout(title, desc, "/blog/", body, blocks))


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def nice_date(d):
    y, m, dd = d.split("-")
    return f"{MONTHS[int(m) - 1]} {int(dd)}, {y}"


def rel_cards(picks):
    cards = []
    for p in picks:
        d = json.loads((ROOT / p["article"]).read_text(encoding="utf-8"))["description"]
        cards.append(f"""<a class="rel-card" href="{e(p['path'])}">
<span class="rel-cover"><img src="{e(p['cover'])}" alt="" width="800" height="450" loading="lazy"></span>
<span class="rel-body"><span class="rel-title">{e(p['title'])}</span><span class="rel-text">{e(d)}</span><span class="rel-date">{e(nice_date(p['date']))}</span></span></a>""")
    return "".join(cards)


def own_posts():
    return [p for p in SITE["blog"] if p.get("article")]


def related(post):
    """'Discover more' block: three other own articles, same app first, newest first."""
    own = [p for p in own_posts() if p["path"] != post["path"]]
    same = [p for p in own if p["app"] == post["app"]]
    rest = [p for p in own if p["app"] != post["app"]]
    return f'<section class="discover"><div class="discover-in"><h2>Discover more</h2><div class="rel-grid">{rel_cards((same + rest)[:3])}</div></div></section>'


def app_guides(a):
    """Own articles about this app (by its page link in the article's buttons), newest first."""
    picks = [p for p in own_posts() if any(c[1] == app_url(a) for c in p.get("ctas", []))]
    picks.sort(key=lambda p: p["date"], reverse=True)
    if not picks:
        return ""
    short = a.get("shortName", a["name"].split(":")[0])
    return f'<section class="discover inline"><div class="discover-in"><div class="section-head"><h2>Guides for {e(short)}</h2><a class="mini" href="/blog/">All articles <span aria-hidden="true">&rarr;</span></a></div><div class="rel-grid">{rel_cards(picks)}</div></div></section>\n'


def articles():
    """Build one page for every blog entry that has its own text (data/articles/*.json)."""
    for post in SITE["blog"]:
        if not post.get("article"):
            continue
        A = json.loads((ROOT / post["article"]).read_text(encoding="utf-8"))
        toc = "".join(f'<li><a href="#{e(s["id"])}">{e(s["title"])}</a></li>' for s in A["sections"]) + ('<li><a href="#faq">FAQ</a></li>' if A.get("faq") else "")
        sections = "\n".join(f'<h2 id="{e(s["id"])}">{e(s["title"])}</h2>\n{s["html"]}' for s in A["sections"])
        intro = "\n".join(f"<p>{t}</p>" for t in A["intro"])
        faq = "\n".join(f'<details class="qa"><summary>{e(f["q"])}</summary><p>{e(f["a"])}</p></details>' for f in A.get("faq", []))
        faq = f'<h2 id="faq">FAQ</h2>\n<div class="qas">\n{faq}\n</div>\n' if faq else ""
        chips = "".join(f'<span class="chip">{e(c)}</span>' for c in post["chips"])
        ctas = "".join(f'<a class="button{" secondary" if i else ""}" href="{e(u)}">{e(t)}</a>' for i, (t, u) in enumerate(post["ctas"]))
        body = f"""<article class="article">
<p class="crumbs"><a href="/blog/">Blog</a></p>
<p class="art-meta">{chips}<span>{e(nice_date(post['date']))}</span><span>{post.get('readMinutes', 5)} min read</span></p>
<h1 class="art-title">{e(A['title'])}</h1>
<div class="art-layout">
<div class="art-main">
{intro}
<p class="in-short"><strong>In short:</strong> {A['short']}</p>
{sections}
{faq}<div class="art-cta"><p>{e(post['ctaText'])}</p><p>{ctas}</p></div>
</div>
<aside class="art-side">
<div class="side-card"><h3>Written by</h3><p class="byline"><span class="avatar">V</span>Vudia</p></div>
<div class="side-card"><h3>Table of contents</h3><ol class="toc">{toc}</ol></div>
</aside>
</div>
</article>
{related(post)}"""
        url = BASE + post["path"]
        blocks = [
            org(),
            {"@type": "BlogPosting", "headline": A["title"], "description": A["description"], "datePublished": post["date"],
             "dateModified": post.get("updated", post["date"]), "mainEntityOfPage": url, "author": {"@type": "Organization", "name": SITE["name"], "url": BASE + "/"},
             "publisher": {"@type": "Organization", "name": SITE["name"], "url": BASE + "/"}},
        ] + ([{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in A["faq"]]}] if A.get("faq") else []) + [
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": SITE["name"], "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Blog", "item": BASE + "/blog/"},
                {"@type": "ListItem", "position": 3, "name": A["title"], "item": url},
            ]},
        ]
        write(post["path"].strip("/") + "/index.html", layout(A["title"] + " – Vudia", A["description"], post["path"], body, blocks, og_type="article"))


def not_found():
    body = """<h1>Page not found</h1>
<p class="lead">This page does not exist.</p>
<p><a href="/">Back to the Vudia home page</a></p>"""
    text = layout("Page not found – Vudia", "This page does not exist.", "/404.html", body, [])
    write("404.html", text.replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"', 1))


def robots():
    parts = [f"User-agent: {b}\nAllow: /\n" for b in BOTS]
    write("robots.txt", "\n".join(parts) + f"\nSitemap: {BASE}/sitemap.xml\n")


def sitemap():
    paths = ["/", "/about/", "/blog/"] + [p["path"] for p in SITE["blog"] if p.get("path")] + [app_url(a) for a in SITE["apps"]]
    urls = "\n".join(
        f"  <url>\n    <loc>{BASE}{p}</loc>\n    <lastmod>{TODAY}</lastmod>\n  </url>" for p in paths
    )
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')


def llms():
    L = [f"# {SITE['name']}", "",
         f"> {SITE['about'][0]} Explore apps for {app_summary()}.", "",
         "Vudia apps are built on Atlassian Forge and listed on the Atlassian Marketplace.",
         f"Vendor page on the Atlassian Marketplace: {SITE['marketplaceVendor']}",
         f"Support: {SITE['email']}", "", "## Apps", ""]
    for a in SITE["apps"]:
        aka = f" Also called: {', '.join(a['alsoKnownAs'])}." if a["alsoKnownAs"] else ""
        L.append(f"- [{a['name']}]({BASE}{app_url(a)}): {a['tagline']}.{aka}")
    L += ["", "## Atlassian Marketplace listings", ""]
    for a in SITE["apps"]:
        L.append(f"- [{a['name']} on the Atlassian Marketplace]({a['listing']}): {a['description']}")
    L += ["", "## Documentation", ""]
    for a in SITE["apps"]:
        L.append(f"- [{a['name']} documentation]({a['docsHome']}): User guide for {a['name']}.")
    L += ["", "## Blog", ""]
    for b in SITE["blog"]:
        if b.get("path"):
            L.append(f"- [{b['title']}]({BASE}{b['path']}): guide on vudia.site.")
        else:
            L.append(f"- [{b['title']}]({b['url']}): {b['app']}, article on the Atlassian Community.")
    L += ["", "## Company", "",
          f"- [About Vudia]({BASE}/about/): Who we are, how to contact us and where to report a security issue."]
    L += ["", "## Policies", ""]
    for a in SITE["apps"]:
        L.append(f"- [{a['name']} privacy policy]({a['privacy']}): What {a['name']} reads from {a.get('platform', 'Jira')} and what it stores.")
        L.append(f"- [{a['name']} security policy]({a['security']}): How {a['name']} is built and how to report a security issue.")
    L += ["", "## Sitemap", "",
          f"- [XML sitemap]({BASE}/sitemap.xml): Every page of vudia.site.", ""]
    write("llms.txt", "\n".join(L))


if __name__ == "__main__":
    home()
    about()
    blog()
    articles()
    for app in SITE["apps"]:
        app_page(app)
    redirects()
    not_found()
    robots()
    sitemap()
    llms()
    print("built", 2 + len(SITE["apps"]), "pages + 404, robots.txt, sitemap.xml, llms.txt")
