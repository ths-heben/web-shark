#!/usr/bin/env python3
"""Builds the static preview of 304shark.info from src/ into dist/.

Each page in src/pages is an HTML fragment that starts with a JSON
comment: <!--{"title": "...", "description": "...", "nav": "shark"}-->
Inside pages and the layout, {{root}} becomes the relative path to the
site root, so the site works in any sub-folder (e.g. GitHub Pages).
"""
import json, pathlib, re, shutil

ROOT = pathlib.Path(__file__).parent
SRC, DIST = ROOT / "src", ROOT / "dist"

NAV = [
    ("shark", "SHARK", "shark/"),
    ("twin", "TWIN SHARK", "twin-shark/"),
    ("treffen", "Shark-Treffen", "treffen/"),
    ("geschichten", "Geschichten", "geschichten/"),
    ("kontakt", "Kontakt", "kontakt/"),
]


def nav_html(active):
    items = []
    for key, label, href in NAV:
        cur = ' aria-current="page"' if key == active else ""
        items.append(f'<li><a href="{{{{root}}}}{href}"{cur}>{label}</a></li>')
    return "\n".join(items)


def build():
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(ROOT / "assets", DIST / "assets")
    for f in ("robots.txt", ".nojekyll"):
        if (SRC / f).exists():
            shutil.copy(SRC / f, DIST / f)
    layout = (SRC / "layout.html").read_text(encoding="utf-8")
    pages = sorted((SRC / "pages").rglob("*.html"))
    for page in pages:
        rel = page.relative_to(SRC / "pages")
        raw = page.read_text(encoding="utf-8")
        m = re.match(r"\s*<!--(\{.*?\})-->\s*", raw, re.S)
        meta = json.loads(m.group(1))
        body = raw[m.end():]
        depth = len(rel.parts) - 1
        root = "../" * depth if depth else "./"
        html = (layout.replace("{{nav}}", nav_html(meta.get("nav")))
                      .replace("{{content}}", body)
                      .replace("{{title}}", meta["title"])
                      .replace("{{description}}", meta.get("description", "")))
        # src="@name" -> responsive image pair (name-S 800w / name-L 2000w)
        html = re.sub(
            r'src="@([\w-]+)"',
            lambda mm: (f'src="{{{{root}}}}assets/img/{mm.group(1)}-L.jpg" '
                        f'srcset="{{{{root}}}}assets/img/{mm.group(1)}-S.jpg 800w, '
                        f'{{{{root}}}}assets/img/{mm.group(1)}-L.jpg 2000w"'),
            html)
        html = re.sub(r'"@@([\w-]+)"', r'"{{root}}assets/img/\1-L.jpg"', html)
        html = html.replace("{{root}}", root)
        # Folder links -> explicit index.html, so the site also works when
        # opened straight from disk (file://), not only on a web server.
        html = re.sub(r'href="((?!https?:|mailto:|#|data:)[^"#]*/)(#[^"]*)?"',
                      lambda mm: f'href="{mm.group(1)}index.html{mm.group(2) or ""}"', html)
        html = re.sub(r'href="(\.\./)+"|href="\./"',
                      lambda mm: mm.group(0)[:-1] + 'index.html"', html)
        out = DIST / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
        print("built", rel)


if __name__ == "__main__":
    build()
