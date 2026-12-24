#!/usr/bin/env python3
"""Check that newsletter editions are wired into the site. Read-only.

Usage: check_editions.py [edition-file.html]
With a file name, style and navigation are checked for that edition only.
Exits 1 if there are errors. Does not check facts or external links.
"""
import re
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parents[4] / "docs"
NEWS = DOCS / "newsletter"
NUMBERED = re.compile(r"(telecom|ai-pm)-edition-(\d+)\.html")
SIGNAL = re.compile(r"ai-signal-\d{4}-\d{2}-\d{2}\.html")

errors, warnings = [], []


def body(html):
    return html.split("<body", 1)[-1]


def main():
    pages = {p.name: p.read_text(encoding="utf-8") for p in NEWS.glob("*.html")}
    listing = pages.pop("index.html")
    home = (DOCS / "index.html").read_text(encoding="utf-8")
    editions = {n: h for n, h in pages.items()
                if NUMBERED.fullmatch(n) or SIGNAL.fullmatch(n)}
    for name in sorted(set(pages) - set(editions)):
        errors.append(f"{name}: file name doesn't match any series")

    target = Path(sys.argv[1]).name if len(sys.argv) > 1 else None
    if target and target not in editions:
        sys.exit(f"No such edition: {target}")

    # The newest edition of each series must be on the homepage.
    newest = {}
    for name in editions:
        m = NUMBERED.fullmatch(name)
        series, key = (m[1], int(m[2])) if m else ("ai-signal", name)
        if series not in newest or key > newest[series][0]:
            newest[series] = (key, name)
    must_be_home = {name for _, name in newest.values()} | ({target} if target else set())

    for name in sorted(editions):
        if f'href="{name}"' not in listing:
            errors.append(f"{name}: no card in newsletter/index.html")
        if name in must_be_home and f'href="newsletter/{name}"' not in home:
            errors.append(f"{name}: no card in docs/index.html")

    count = re.search(r"Browse all (\d+) editions", home)
    if not count:
        warnings.append("docs/index.html: 'Browse all N editions' not found")
    elif int(count[1]) != len(editions):
        errors.append(f"docs/index.html: says {count[1]} editions, there are {len(editions)}")

    for name, html in sorted(editions.items()):
        if target and name != target:
            continue
        report = errors if target else warnings
        m = NUMBERED.fullmatch(name)
        if m:
            series, n = m[1], int(m[2])
            if not re.search(rf"masthead-edition[^>]*>\s*Edition #{n}\s*<", html):
                errors.append(f"{name}: masthead doesn't say Edition #{n}")
            prev, nxt = (f"{series}-edition-{i}.html" for i in (n - 1, n + 1))
            if prev in editions and f'href="{prev}"' not in html:
                report.append(f"{name}: no link to previous edition")
            if nxt in editions and f'href="{nxt}"' not in html:
                report.append(f"{name}: no link to next edition")
            if target and prev in editions and f'href="{name}"' not in editions[prev]:
                errors.append(f"{prev}: no link to {name}")
        dashes = len(re.findall(r"—|&mdash;|(?<=\s)--(?=\s)", re.sub(r"<!--.*?-->", "", body(html), flags=re.S)))
        if dashes:
            report.append(f"{name}: {dashes} em-dashes or ' -- ' in the text")
        for tag, pat in (("title", r"<title>[^<]+"), ("meta description", r'name="description" content="[^"]+'),
                         ("h1", r"<h1")):
            if not re.search(pat, html):
                errors.append(f"{name}: missing {tag}")
        for href in re.findall(r'href="([^"#:?]+)"', html):
            if not (NEWS / href).exists():
                errors.append(f"{name}: broken local link {href}")

    for label, items in (("ERROR", errors), ("warning", warnings)):
        for item in items:
            print(f"{label}: {item}")
    print(f"{len(editions)} editions, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
