"""Check a generated site: every relative href/src must point at an existing file.

Usage: python -I check_site.py <site-dir>
Also reports any leftover script/event-handler markup inside page bodies.
"""
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote


def main():
    site = Path(sys.argv[1]).resolve()
    broken = Counter()
    kinds = Counter()
    risky = []
    n = 0
    for f in site.rglob("*.html"):
        n += 1
        text = f.read_text(encoding="utf-8")
        for attr, url in re.findall(r'\s(href|src)="([^"]*)"', text):
            url = url.replace("&amp;", "&")
            if url.startswith("#"):
                kinds["anchor"] += 1
                continue
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", url):
                kinds["wayback" if "web.archive.org" in url else "external"] += 1
                continue
            kinds["local"] += 1
            target = (f.parent / unquote(url.split("#")[0].split("?")[0])).resolve()
            if not target.exists():
                broken[(str(f.relative_to(site)), url)] += 1
        m = re.search(r'<article class="wa-content">(.*)</article>', text, re.S)
        if m:
            body = m.group(1)
            if re.search(r"<script|<iframe|<object|<embed|<form|\son\w+\s*=|javascript:", body, re.I):
                risky.append(str(f.relative_to(site)))
    print(f"html files: {n}  links: {dict(kinds)}")
    print(f"broken local links: {len(broken)}")
    for (page, url), _ in list(broken.items())[:25]:
        print("  ", page, "->", url)
    print(f"pages with risky markup in body: {len(risky)}")
    for r in risky[:15]:
        print("  ", r)


if __name__ == "__main__":
    main()
