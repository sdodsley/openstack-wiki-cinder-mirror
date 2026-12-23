"""Build a download manifest from Wayback CDX listings.

Usage: python -I build_manifest.py <cdx-dir> <manifest.tsv> <file1.txt> [file2.txt ...]
Each CDX line: original timestamp statuscode mimetype length digest
Manifest line: page-key <TAB> timestamp <TAB> original-url <TAB> digest
"""
import re
import sys
from pathlib import Path

JUNK = ("%3e", "%3c", "&lt", "&quot", "%5c", "%e2", "%c3", "[", "?ref=", "%cc")


def norm(url: str) -> str:
    u = re.sub(r"^https?://", "", url)
    u = u.replace(":80/", "/", 1).replace(":443/", "/", 1)
    return u


def page_key(u: str) -> str:
    # wiki.openstack.org/wiki/Foo/Bar -> Foo/Bar ; old style -> _old/Foo
    path = u.split("/", 1)[1] if "/" in u else ""
    if path.startswith("wiki/"):
        return path[5:]
    if path.startswith("w/index.php?title="):
        return path[len("w/index.php?title="):]
    return "_oldstyle/" + path


def main() -> None:
    cdx_dir = Path(sys.argv[1])
    out = Path(sys.argv[2])
    rows = {}
    skipped = 0
    for name in sys.argv[3:]:
        for line in (cdx_dir / name).read_text(encoding="utf-8", errors="replace").splitlines():
            parts = line.split(" ")
            if len(parts) < 6:
                continue
            original, ts, status, mime, _length, digest = parts[:6]
            if status != "200" or "html" not in mime:
                continue
            u = norm(original)
            low = u.lower()
            if any(j in low for j in JUNK) or u.endswith((",", ".", "?", "_", "-")):
                skipped += 1
                continue
            key = page_key(u).rstrip("/")
            if not key:
                continue
            # one row per (page, digest): keep the earliest capture of each digest
            k = (key, digest)
            if k not in rows or ts < rows[k][0]:
                rows[k] = (ts, original)
    lines = sorted(f"{key}\t{ts}\t{orig}\t{digest}" for (key, digest), (ts, orig) in rows.items())
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    pages = {line.split("\t")[0] for line in lines}
    print(f"captures: {len(lines)}  pages: {len(pages)}  junk-skipped: {skipped}")


if __name__ == "__main__":
    main()
