"""List wiki pages linked from the downloaded captures that are not yet in any manifest.

Usage: python -I extract_links.py <archive-dir> <out-keys.txt>
"""
import gzip
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

SKIP_NS = ("Special:", "File:", "User:", "User_talk:", "Help:", "OpenStack:", "MediaWiki:", "Image:", "Media:")


def main():
    arch = Path(sys.argv[1])
    known = set()
    for mf in (arch / "index").glob("manifest*.tsv"):
        for line in mf.read_text(encoding="utf-8").splitlines():
            if line.strip():
                known.add(unquote(line.split("\t")[0]).replace(" ", "_"))
    counts = Counter()
    for f in (arch / "raw").glob("*/*.html"):
        data = f.read_bytes()
        if data[:2] == b"\x1f\x8b":
            data = gzip.decompress(data)
        html = data.decode("utf-8", errors="replace")
        start = html.find('id="mw-content-text"')
        if start < 0:
            continue
        end = html.find('class="printfooter"', start)
        seg = html[start:end if end > 0 else len(html)]
        for m in re.finditer(r'<a\s[^>]*href="/wiki/([^"#?]+)"([^>]*)>', seg):
            if 'class="new"' in m.group(0):
                continue
            key = unquote(m.group(1)).replace(" ", "_")
            if key.startswith(SKIP_NS) or key in known:
                continue
            counts[key] += 1
    lines = [k for k, _ in counts.most_common()]
    Path(sys.argv[2]).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"new linked pages: {len(lines)}")
    for k, n in counts.most_common(400):
        print(n, k)


if __name__ == "__main__":
    main()
