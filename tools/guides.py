"""Guides (how-to articles) of the Kiube site: renderer, URLs, sitemap and llms.txt helpers.

The texts live in guides_en.py, guides_pt.py and guides_es.py (one dict per guide).
build.py calls write_all(); nothing here runs on import.

Content mini-format (see the content modules):
  blocks: "text"                      -> <p>
          ("h3", "text")
          ("alg", "R U R' U'")        -> one algorithm on its own line
          ("ul", [..]) / ("ol", [..]) -> lists (items are inline HTML)
          ("table", [headers], [rows])
          ("note", "text")            -> callout
          ("img", "stage_1_white_cross", "alt", "caption")
          ("svg", "pyramid")          -> an inline diagram (see DIAGRAMS)
  inline: [[R U R' U']] becomes <code class="alg">R U R' U'</code>; other inline HTML is allowed.
"""
import html
import json
import re
import importlib

KEYS = ["solve3", "notation", "solve2", "pyra", "solve4", "solve5"]
GUIDES_DATE = "2026-11-30"          # ISO date of the guides (datePublished / dateModified / sitemap lastmod)
GUIDES_DATE_HUMAN = {"en": "November 30, 2026", "pt": "30 de novembro de 2026", "es": "30 de noviembre de 2026"}
MODULES = {"en": "guides_en", "pt": "guides_pt", "es": "guides_es"}
FOLDER = {"en": "guides", "pt": "guias", "es": "guias"}   # folder of the guides inside the language folder
_CONTENT = {}


def content(lang):
    if lang not in _CONTENT:
        mod = importlib.import_module(MODULES[lang])
        _CONTENT[lang] = (mod.UI, mod.GUIDES)
    return _CONTENT[lang]


# ---------------------------------------------------------------- URLs
def path(lang, key=None):
    """Absolute path of the hub (key None) or of a guide, with the trailing slash."""
    base = ("/" if lang == "en" else "/" + lang + "/") + FOLDER[lang] + "/"
    if key is None:
        return base
    return base + content(lang)[1][key]["slug"] + "/"


def url(base, lang, key=None):
    return base + path(lang, key)


def home_path(lang):
    return "/" if lang == "en" else "/" + lang + "/"


def all_pages():
    """[(key or None)] for the hub and every guide."""
    return [None] + KEYS


# ---------------------------------------------------------------- text helpers
_ALG = re.compile(r"\[\[(.+?)\]\]")


_LANG = ["en"]   # language being rendered (for the {key} links)


def inline(s):
    for k in KEYS:
        s = s.replace("{%s}" % k, path(_LANG[0], k))
    return _ALG.sub(lambda m: '<code class="alg">%s</code>' % html.escape(m.group(1), quote=False), s)


def plain(s):
    s = _ALG.sub(lambda m: m.group(1), s)
    s = re.sub(r"<[^>]+>", "", s)
    return html.unescape(s)


def esc(s):
    return html.escape(s, quote=True)


DIAGRAMS = {
    # tetrahedron seen from the front: U on top, L and R at the base, B behind
    "pyramid": {
        "w": 360, "h": 270,
        "svg": """<svg viewBox="0 0 360 270" role="img" aria-labelledby="pyr-t" xmlns="http://www.w3.org/2000/svg">
<title id="pyr-t">{alt}</title>
<polygon points="180,30 60,200 300,200" fill="#131d3f" stroke="#9ba7cc" stroke-width="3" stroke-linejoin="round"/>
<line x1="180" y1="30" x2="195" y2="130" stroke="#9ba7cc" stroke-width="3" stroke-dasharray="7 6"/>
<line x1="195" y1="130" x2="60" y2="200" stroke="#9ba7cc" stroke-width="3" stroke-dasharray="7 6"/>
<line x1="195" y1="130" x2="300" y2="200" stroke="#9ba7cc" stroke-width="3" stroke-dasharray="7 6"/>
<g font-family="ui-monospace,Menlo,Consolas,monospace" font-weight="800" font-size="26" fill="#f2f5ff" text-anchor="middle">
<circle cx="180" cy="30" r="17" fill="#ffc800"/><text x="180" y="39" fill="#14182b">U</text>
<circle cx="60" cy="200" r="17" fill="#3d8bff"/><text x="60" y="209" fill="#14182b">L</text>
<circle cx="300" cy="200" r="17" fill="#00c466"/><text x="300" y="209" fill="#14182b">R</text>
<circle cx="195" cy="130" r="17" fill="#ff7a1a"/><text x="195" y="139" fill="#14182b">B</text>
</g>
<g font-family="-apple-system,Helvetica,Arial,sans-serif" font-size="15" fill="#9ba7cc" text-anchor="middle">
<text x="180" y="236">{front}</text>
</g>
</svg>""",
    },
}


# ---------------------------------------------------------------- blocks
def render_blocks(blocks, lang, ctx):
    out = []
    for b in blocks:
        if isinstance(b, str):
            out.append("<p>%s</p>" % inline(b))
            continue
        kind = b[0]
        if kind == "h3":
            out.append("<h3>%s</h3>" % inline(b[1]))
        elif kind == "alg":
            out.append('<p class="algline"><code class="alg">%s</code></p>' % html.escape(b[1], quote=False))
        elif kind in ("ul", "ol"):
            out.append("<%s>%s</%s>" % (kind, "".join("<li>%s</li>" % inline(i) for i in b[1]), kind))
        elif kind == "note":
            out.append('<aside class="note"><p>%s</p></aside>' % inline(b[1]))
        elif kind == "table":
            head = "".join('<th scope="col">%s</th>' % inline(h) for h in b[1])
            rows = "".join("<tr>%s</tr>" % "".join(
                ("<th scope=\"row\">%s</th>" if i == 0 and len(b) > 3 and b[3] else "<td>%s</td>") % inline(c)
                for i, c in enumerate(r)) for r in b[2])
            out.append('<div class="tablewrap"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (head, rows))
        elif kind == "img":
            out.append('<figure class="stagefig"><img src="/assets/stages/%s.svg" alt="%s" width="96" height="96" loading="lazy">'
                       '<figcaption>%s</figcaption></figure>' % (b[1], esc(b[2]), inline(b[3])))
        elif kind == "svg":
            d = DIAGRAMS[b[1]]
            ui = content(lang)[0]
            out.append('<figure class="diagram">%s<figcaption>%s</figcaption></figure>' % (
                d["svg"].format(alt=esc(ui["pyramid_alt"]), front=esc(ui["pyramid_front"])), inline(ui["pyramid_caption"])))
        else:
            raise ValueError("unknown block %r" % (kind,))
    return "\n".join(out)


def slugify_id(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


# ---------------------------------------------------------------- page parts
def head(lang, key, title, desc, ctx, jsonld, og_type="article"):
    BASE, T, LANGS, HL = ctx["BASE"], ctx["T"], ctx["LANGS"], ctx["HL"]
    t = T[lang]
    canon = url(BASE, lang, key)
    alts = "\n".join('<link rel="alternate" hreflang="%s" href="%s">' % (HL[l], url(BASE, l, key)) for l in LANGS)
    share = "%s/assets/share-%s.png" % (BASE, lang if lang != "es" else "en")
    ld = "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(o, ensure_ascii=False) for o in jsonld)
    ui = content(lang)[0]
    return '''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#0a0f24">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
{alts}
<link rel="alternate" hreflang="x-default" href="{xdef}">
<link rel="icon" href="/icon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:site_name" content="Kiube">
<meta property="og:url" content="{canon}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{share}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{share_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{share}">
<meta name="twitter:image:alt" content="{share_alt}">
<link rel="stylesheet" href="/assets/style.css">
{ld}</head>
<body>
<a class="skip" href="#main">{skip}</a>
'''.format(lang=t["html_lang"], title=esc(title), desc=esc(desc), canon=canon, alts=alts,
           xdef=url(BASE, "en", key), og_type=og_type, share=share, share_alt=esc(t["share_alt"]),
           ld=ld, skip=esc(t["skip"]))


def topbar(lang, key, ctx):
    t, ui = ctx["T"][lang], content(lang)[0]
    langs = "\n    ".join(
        '<a class="lang" href="%s" hreflang="%s" lang="%s">%s</a>' % (path(l, key), ctx["HL"][l], ctx["HL"][l], ctx["SHORT"][l])
        for l in ctx["LANGS"] if l != lang)
    return '''<header class="topbar"><div class="in">
  <a class="brand" href="{home}"><img src="/icon.png" alt="" width="28" height="28">Kiube</a>
  <nav aria-label="Main">
    <a href="{hub}">{guides}</a>
    {langs}
  </nav>
</div></header>
'''.format(home=home_path(lang), hub=path(lang), guides=esc(ui["guides"]), langs=langs)


def footer(lang, key, ctx):
    t, ui = ctx["T"][lang], content(lang)[0]
    pre = home_path(lang)
    langs = "\n  ".join('<a href="%s" hreflang="%s" lang="%s">%s</a>' % (path(l, key), ctx["HL"][l], ctx["HL"][l], ctx["NAMES"][l])
                        for l in ctx["LANGS"] if l != lang)
    return '''<footer><div class="wrap">
  <span class="grow">© 2026 Gilberto Amaral</span>
  <a href="{hub}">{guides}</a>
  <a href="{pre}about.html">{about}</a>
  <a href="{pre}privacy.html">{privacy}</a>
  <a href="mailto:contato@amaral.pro">{contact}</a>
  {langs}
</div></footer>
</body>
</html>
'''.format(hub=path(lang), guides=esc(ui["guides"]), pre=pre, about=esc(t["about"]), privacy=esc(t["privacy"]),
           contact=esc(t["contact"]), langs=langs)


def breadcrumbs(lang, key, ctx):
    ui, g = content(lang)
    items = [(ui["crumb_home"], home_path(lang)), (ui["guides"], path(lang))]
    if key is not None:
        items.append((g[key]["crumb"], None))
    lis = "".join('<li><a href="%s">%s</a></li>' % (u, esc(n)) if u else '<li aria-current="page">%s</li>' % esc(n)
                  for n, u in items)
    return '<nav class="crumbs" aria-label="%s"><ol>%s</ol></nav>' % (esc(ui["breadcrumb_label"]), lis)


def breadcrumb_ld(lang, key, ctx):
    ui, g = content(lang)
    items = [(ui["crumb_home"], ctx["BASE"] + home_path(lang)), (ui["guides"], url(ctx["BASE"], lang))]
    if key is not None:
        items.append((g[key]["crumb"], url(ctx["BASE"], lang, key)))
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(items, 1)]}


def cta_box(lang, ctx):
    t, ui = ctx["T"][lang], content(lang)[0]
    from urllib.parse import quote
    return '''<aside class="guide-cta" aria-labelledby="cta-h">
  <h2 id="cta-h">{h}</h2>
  <p>{p}</p>
  <p class="row"><a class="btn primary" href="mailto:contato@amaral.pro?subject={subj}">{notify}</a>
  <a class="btn ghost" href="{home}">{more}</a></p>
</aside>'''.format(h=esc(ui["cta_h"]), p=inline(ui["cta_p"]), subj=quote(t["notify_subject"]), notify=esc(t["cta_notify"]),
                   home=home_path(lang), more=esc(ui["cta_more"]))


def related_box(lang, key, ctx):
    ui, g = content(lang)
    cards = "".join('<li><a href="%s"><strong>%s</strong><span>%s</span></a></li>' % (
        path(lang, k), esc(g[k]["crumb"]), esc(g[k]["blurb"])) for k in g[key]["related"])
    return '<section class="related" aria-labelledby="rel-h"><h2 id="rel-h">%s</h2><ul class="cards">%s</ul>' \
           '<p><a href="%s">%s</a></p></section>' % (esc(ui["related"]), cards, path(lang), esc(ui["all_guides"]))


def jsonld_for(lang, key, ctx, g, sections):
    BASE = ctx["BASE"]
    ui = content(lang)[0]
    page = url(BASE, lang, key)
    author = {"@type": "Person", "name": "Gilberto Amaral"}
    publisher = {"@type": "Organization", "name": "Kiube", "url": BASE + "/", "logo": {"@type": "ImageObject", "url": BASE + "/icon.png"}}
    common = {"@context": "https://schema.org", "name": g["h1"], "description": g["desc"], "inLanguage": ctx["HL"][lang],
              "datePublished": GUIDES_DATE, "dateModified": GUIDES_DATE, "author": author, "publisher": publisher,
              "mainEntityOfPage": page, "url": page, "image": BASE + "/assets/stages/stage_1_white_cross.svg" if key == "solve3" else BASE + "/icon.png"}
    objs = []
    steps = [s for s in sections if s.get("step")]
    if steps:
        howto = dict(common)
        howto["@type"] = "HowTo"
        howto["step"] = []
        for i, s in enumerate(steps, 1):
            text = next(plain(b) for b in s["blocks"] if isinstance(b, str))
            st = {"@type": "HowToStep", "position": i, "name": plain(s["h2"]), "text": text,
                  "url": "%s#%s" % (page, s["id"])}
            img = next((b[1] for b in s["blocks"] if not isinstance(b, str) and b[0] == "img"), None)
            if img:
                st["image"] = "%s/assets/stages/%s.svg" % (BASE, img)
            howto["step"].append(st)
        objs.append(howto)
    else:
        art = dict(common)
        art["@type"] = "Article"
        art["headline"] = g["h1"]
        objs.append(art)
    objs.append(breadcrumb_ld(lang, key, ctx))
    return objs


def render_guide(lang, key, ctx):
    _LANG[0] = lang
    ui, guides = content(lang)
    g = guides[key]
    sections = g["sections"]
    for s in sections:
        s.setdefault("id", slugify_id(plain(s["h2"])))
    t = ctx["T"][lang]
    out = [head(lang, key, g["title"], g["desc"], ctx, jsonld_for(lang, key, ctx, g, sections)), topbar(lang, key, ctx)]
    out.append('<main class="page guide" id="main">\n<article>\n')
    out.append(breadcrumbs(lang, key, ctx))
    out.append('\n<h1>%s</h1>\n' % inline(g["h1"]))
    out.append('<p class="small updated">%s: <time datetime="%s">%s</time></p>\n' % (
        esc(ui["updated"]), GUIDES_DATE, GUIDES_DATE_HUMAN[lang]))
    out.append("\n".join('<p class="lead">%s</p>' % inline(p) for p in g["lead"]) + "\n")
    if len(sections) >= 4:
        lis = "".join('<li><a href="#%s">%s</a></li>' % (s["id"], inline(s["h2"])) for s in sections)
        out.append('<nav class="toc" aria-labelledby="toc-h"><h2 id="toc-h">%s</h2><ol>%s</ol></nav>\n' % (esc(ui["on_page"]), lis))
    for s in sections:
        out.append('<section id="%s">\n<h2>%s</h2>\n%s\n</section>\n' % (s["id"], inline(s["h2"]), render_blocks(s["blocks"], lang, ctx)))
    out.append('</article>\n')
    out.append(related_box(lang, key, ctx) + "\n")
    out.append(cta_box(lang, ctx) + "\n")
    out.append('</main>\n')
    out.append(footer(lang, key, ctx))
    return "".join(out)


def render_hub(lang, ctx):
    _LANG[0] = lang
    ui, guides = content(lang)
    page = url(ctx["BASE"], lang)
    items = [{"@type": "ListItem", "position": i, "url": url(ctx["BASE"], lang, k), "name": guides[k]["crumb"]}
             for i, k in enumerate(KEYS, 1)]
    coll = {"@context": "https://schema.org", "@type": "CollectionPage", "name": ui["hub_h1"], "description": ui["hub_desc"],
            "url": page, "inLanguage": ctx["HL"][lang], "dateModified": GUIDES_DATE,
            "mainEntity": {"@type": "ItemList", "itemListElement": items}}
    out = [head(lang, None, ui["hub_title"], ui["hub_desc"], ctx, [coll, breadcrumb_ld(lang, None, ctx)], og_type="website"),
           topbar(lang, None, ctx)]
    out.append('<main class="page guide" id="main">\n')
    out.append(breadcrumbs(lang, None, ctx))
    out.append('\n<h1>%s</h1>\n' % inline(ui["hub_h1"]))
    out.append('<p class="small updated">%s: <time datetime="%s">%s</time></p>\n' % (esc(ui["updated"]), GUIDES_DATE, GUIDES_DATE_HUMAN[lang]))
    out.append("\n".join('<p class="lead">%s</p>' % inline(p) for p in ui["hub_lead"]) + "\n")
    cards = "".join('<li><a href="%s"><strong>%s</strong><span>%s</span></a></li>' % (
        path(lang, k), esc(guides[k]["hub_title"]), esc(guides[k]["blurb"])) for k in KEYS)
    out.append('<section aria-labelledby="all-h"><h2 id="all-h">%s</h2><ul class="cards big">%s</ul></section>\n' % (esc(ui["hub_list_h"]), cards))
    out.append(cta_box(lang, ctx) + "\n</main>\n")
    out.append(footer(lang, None, ctx))
    return "".join(out)


def home_section(lang, ctx):
    """The 'Guides' section of the home page (inserted by build.py)."""
    ui, guides = content(lang)
    cards = "".join('<li><a href="%s"><strong>%s</strong><span>%s</span></a></li>' % (
        path(lang, k), esc(guides[k]["hub_title"]), esc(guides[k]["blurb"])) for k in KEYS)
    return '''<section class="block" id="guides">
  <div class="wrap">
    <p class="eyebrow">{eb}</p>
    <h2>{h2}</h2>
    <p class="lead">{lead}</p>
    <ul class="cards big">{cards}</ul>
    <p style="margin-top:22px"><a class="btn ghost" href="{hub}">{all}</a></p>
  </div>
</section>
'''.format(eb=esc(ui["home_eyebrow"]), h2=esc(ui["home_h2"]), lead=esc(ui["home_lead"]), cards=cards, hub=path(lang), all=esc(ui["all_guides"]))


# ---------------------------------------------------------------- sitemap / llms.txt / writing
def sitemap_rows(ctx):
    rows = []
    for key in all_pages():
        alts = "".join('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (ctx["HL"][l], url(ctx["BASE"], l, key))
                       for l in ctx["LANGS"])
        alts += '<xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % url(ctx["BASE"], "en", key)
        for lang in ctx["LANGS"]:
            rows.append("  <url><loc>%s</loc><lastmod>%s</lastmod>%s</url>" % (url(ctx["BASE"], lang, key), GUIDES_DATE, alts))
    return rows


def llms_section(ctx):
    lines = ["## Guides (how to solve the puzzles)", ""]
    names = {"en": "English", "pt": "Portuguese", "es": "Spanish"}
    for lang in ctx["LANGS"]:
        ui, g = content(lang)
        lines.append("- [%s (%s)](%s): %s" % (ui["hub_h1"].replace("<em>", "").replace("</em>", ""), names[lang],
                                              url(ctx["BASE"], lang), ui["hub_desc"]))
        for k in KEYS:
            lines.append("  - [%s](%s): %s" % (g[k]["title"], url(ctx["BASE"], lang, k), g[k]["desc"]))
    return "\n".join(lines) + "\n"


def validate(ctx):
    for lang in ctx["LANGS"]:
        ui, g = content(lang)
        assert len(ui["hub_title"]) <= 60 and len(ui["hub_desc"]) <= 155, (lang, "hub")
        slugs = set()
        for k in KEYS:
            assert len(g[k]["title"]) <= 60, (lang, k, len(g[k]["title"]), g[k]["title"])
            assert len(g[k]["desc"]) <= 155, (lang, k, len(g[k]["desc"]), g[k]["desc"])
            assert g[k]["slug"] not in slugs, (lang, k)
            slugs.add(g[k]["slug"])
        titles = [g[k]["title"] for k in KEYS] + [ui["hub_title"]]
        assert len(set(titles)) == len(titles), (lang, "duplicate titles")


def write_all(root, ctx):
    validate(ctx)
    for lang in ctx["LANGS"]:
        for key in all_pages():
            d = root / path(lang, key).strip("/")
            d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(render_hub(lang, ctx) if key is None else render_guide(lang, key, ctx))
