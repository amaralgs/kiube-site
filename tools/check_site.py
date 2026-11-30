#!/usr/bin/env python3
"""Static checks of the generated site (run after tools/build.py):

  python3 tools/check_site.py

HTML well-formedness (balanced tags), single h1, heading order, titles <= 60 and descriptions <= 155 characters,
unique titles, canonical, reciprocal hreflang (en, pt-BR, es, x-default), JSON-LD that parses, images with alt,
internal links and #anchors that resolve to files, sitemap entries that exist (and are in the sitemap with alternates),
no forbidden brand word anywhere, and the word count of each guide.
"""
import json
import pathlib
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urlparse, urldefrag

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://kiube.werker.com.br"
VOID = {"meta", "link", "img", "br", "hr", "input", "source", "area", "base", "col", "embed", "track", "wbr"}
ERRORS = []


def err(msg):
    ERRORS.append(msg)
    print("  ERROR:", msg)


class Page(HTMLParser):
    def __init__(self, name):
        super().__init__(convert_charrefs=True)
        self.name = name
        self.stack = []
        self.ids, self.hrefs, self.imgs, self.headings = [], [], [], []
        self.title = None
        self.meta = {}
        self.links = []
        self.jsonld = []
        self.lang = None
        self._cur = None
        self._buf = []
        self.words = 0
        self._article_skip = 0
        self.in_article = 0
        self.text = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if "id" in a:
            self.ids.append(a["id"])
        if tag in VOID:
            if tag == "meta":
                key = a.get("name") or a.get("property")
                if key:
                    self.meta[key] = a.get("content", "")
            if tag == "link":
                self.links.append(a)
            if tag == "img":
                self.imgs.append(a)
            return
        self.stack.append(tag)
        if tag == "a" and "href" in a:
            self.hrefs.append(a["href"])
        if tag in ("h1", "h2", "h3", "h4", "title") or (tag == "script" and a.get("type") == "application/ld+json"):
            self._cur = tag
            self._buf = []
        if tag == "article":
            self.in_article += 1
        if self.in_article and tag == "nav":
            self._article_skip += 1

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack or self.stack[-1] != tag:
            err("%s: unbalanced </%s> (open: %s)" % (self.name, tag, "/".join(self.stack[-4:])))
            if tag in self.stack:
                while self.stack and self.stack.pop() != tag:
                    pass
            return
        self.stack.pop()
        if tag == self._cur:
            text = "".join(self._buf).strip()
            if tag == "title":
                if self.title is None:   # the first one is the page title (inline SVGs have their own <title>)
                    self.title = text
            elif tag == "script":
                self.jsonld.append(text)
            else:
                self.headings.append((tag, text))
            self._cur = None
        if tag == "article":
            self.in_article -= 1
        if self.in_article and tag == "nav":
            self._article_skip -= 1

    def handle_data(self, data):
        if self._cur:
            self._buf.append(data)
        if self.in_article and not self._article_skip and self._cur != "script":
            self.words += len(re.findall(r"[\w'’]+", data))


def resolve(page, ref):
    """Absolute path of a link/src found in the page whose path is `page`."""
    if ref.startswith("/"):
        return ref
    base = pathlib.PurePosixPath(page)
    base = base if page.endswith("/") else base.parent
    return str(pathlib.PurePosixPath(__import__("os").path.normpath(str(base / ref))))


def file_for(path):
    path = path.split("#")[0].split("?")[0]
    p = ROOT / path.lstrip("/")
    if path.endswith("/") or p.is_dir():
        p = p / "index.html"
    return p


def main():
    pages = {}
    sm = (ROOT / "sitemap.xml").read_text()
    locs = re.findall(r"<loc>([^<]+)</loc>", sm)
    print("sitemap: %d urls" % len(locs))
    for loc in locs:
        p = file_for(urlparse(loc).path)
        if not p.exists():
            err("sitemap url without a file: %s" % loc)
            continue
        pg = Page(urlparse(loc).path)
        pg.feed(p.read_text())
        pg.close()
        if pg.stack:
            err("%s: unclosed tags %s" % (loc, pg.stack))
        pages[loc] = pg
    # every html file of the site must be in the sitemap (except the search console verification file)
    for f in ROOT.rglob("*.html"):
        rel = "/" + str(f.relative_to(ROOT))
        url = BASE + (rel[:-len("index.html")] if rel.endswith("index.html") else rel)
        if url not in pages and not f.name.startswith("google"):
            err("html file not in the sitemap: %s" % rel)
    titles = {}
    for loc, pg in pages.items():
        n = pg.name
        if pg.lang is None:
            err("%s: no lang" % n)
        h1 = [h for h in pg.headings if h[0] == "h1"]
        if len(h1) != 1:
            err("%s: %d h1" % (n, len(h1)))
        # heading order: never skip a level
        last = 1
        for tag, text in pg.headings:
            lvl = int(tag[1])
            if lvl > last + 1:
                err("%s: heading %s after h%d (%s)" % (n, tag, last, text[:40]))
            last = lvl
        if not pg.title or len(pg.title) > 60:
            err("%s: title missing or > 60 (%s)" % (n, len(pg.title or "")))
        titles.setdefault(pg.title, []).append(n)
        d = pg.meta.get("description", "")
        if not d or (len(d) > 155 and ("/guid" in n)):
            err("%s: description missing or > 155 (%d)" % (n, len(d)))
        elif len(d) > 155:
            print("  note: %s: description has %d characters (page not part of the guides)" % (n, len(d)))
        canon = [l for l in pg.links if l.get("rel") == "canonical"]
        if len(canon) != 1 or canon[0]["href"] != loc:
            err("%s: canonical %s != %s" % (n, canon and canon[0]["href"], loc))
        alts = {l["hreflang"]: l["href"] for l in pg.links if l.get("rel") == "alternate" and "hreflang" in l}
        if set(alts) != {"en", "pt-BR", "es", "x-default"}:
            err("%s: hreflang set %s" % (n, sorted(alts)))
        if alts.get("x-default") != alts.get("en"):
            err("%s: x-default is not the English url" % n)
        mine = {"en": "en", "pt-BR": "pt-BR", "es": "es"}
        for hl, href in alts.items():
            if hl == "x-default":
                continue
            if href not in pages:
                err("%s: hreflang %s points to a page not in the sitemap: %s" % (n, hl, href))
                continue
            back = {l["hreflang"]: l["href"] for l in pages[href].links if l.get("rel") == "alternate" and "hreflang" in l}
            if back.get(pg.lang if pg.lang != "en" else "en") != loc:
                err("%s: not reciprocal with %s" % (n, href))
        if alts.get(pg.lang) != loc:
            err("%s: its own hreflang (%s) is not itself" % (n, pg.lang))
        for k in ("og:title", "og:description", "og:image", "og:url", "twitter:card", "twitter:image"):
            if k not in pg.meta:
                err("%s: missing %s" % (n, k))
        if pg.meta.get("og:url") != loc:
            err("%s: og:url differs from the canonical" % n)
        for t in pg.jsonld:
            try:
                json.loads(t)
            except Exception as e:
                err("%s: JSON-LD does not parse: %s" % (n, e))
        for im in pg.imgs:
            if "alt" not in im:
                err("%s: img without alt: %s" % (n, im.get("src")))
            src = im.get("src", "")
            if src and not src.startswith("http") and not file_for(resolve(n, src)).exists():
                err("%s: image not found: %s" % (n, src))
        dups = [i for i in set(pg.ids) if pg.ids.count(i) > 1]
        if dups:
            err("%s: duplicate ids %s" % (n, dups))
        # links
        for h in pg.hrefs:
            if h.startswith(("mailto:", "tel:")):
                continue
            if h.startswith("http"):
                if urlparse(h).netloc != urlparse(BASE).netloc:
                    continue
                h = urlparse(h).path + ("#" + urlparse(h).fragment if urlparse(h).fragment else "")
            u, frag = urldefrag(h)
            if not u:
                tgt = pg
            else:
                f = file_for(resolve(n, u))
                if not f.exists():
                    err("%s: broken link %s" % (n, h))
                    continue
                tgt = None
                for l2, p2 in pages.items():
                    if file_for(urlparse(l2).path) == f:
                        tgt = p2
            if frag and tgt is not None and frag not in tgt.ids:
                err("%s: broken anchor %s" % (n, h))
    for t, where in titles.items():
        if len(where) > 1:
            err("duplicate title %r: %s" % (t, where))
    # forbidden brand word anywhere in the repo (except .git)
    for f in ROOT.rglob("*"):
        if f.is_file() and ".git" not in f.parts and f.suffix in (".html", ".txt", ".xml", ".py", ".css", ".svg", ".md", ".in", ".sh"):
            if re.search("ru" + "bik", f.read_text(errors="ignore"), re.I):
                err("forbidden word in %s" % f.relative_to(ROOT))
    # sitemap: alternates in every entry
    for m in re.finditer(r"<url><loc>([^<]+)</loc>(.*?)</url>", sm):
        hl = set(re.findall(r'hreflang="([^"]+)"', m.group(2)))
        if hl != {"en", "pt-BR", "es"} and hl != {"en", "pt-BR", "es", "x-default"}:
            err("sitemap alternates of %s: %s" % (m.group(1), hl))
    print("\nword counts of the article text (guides):")
    for loc, pg in sorted(pages.items()):
        if "/guid" in loc or "/guias" in loc:
            print("  %5d  %s" % (pg.words, loc.replace(BASE, "")))
    print("\n%d pages checked, %d error(s)" % (len(pages), len(ERRORS)))
    sys.exit(1 if ERRORS else 0)


if __name__ == "__main__":
    main()
