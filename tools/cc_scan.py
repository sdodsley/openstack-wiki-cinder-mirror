"""Scan Common Crawl indexes for wiki.openstack.org pages under given prefixes.

Usage: python -I cc_scan.py <out.tsv> <max-crawls> <prefix> [prefix ...]
Writes: page-url <TAB> crawl-id <TAB> timestamp <TAB> status <TAB> filename <TAB> offset <TAB> length
"""
import json
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import quote

UA = "Mozilla/5.0 (archive-research-script)"


def get(url, tries=4):
    for attempt in range(1, tries + 1):
        proc = subprocess.run(["curl", "-s", "-A", UA, "--max-time", "120", "-w", "\n%{http_code}", url],
                              capture_output=True, text=True, encoding="utf-8", errors="replace")
        body, _, code = proc.stdout.rpartition("\n")
        code = code.strip()
        if code == "200":
            return body
        if code == "404":
            return ""
        time.sleep(8 * attempt)
    return None


def main():
    out = Path(sys.argv[1])
    max_crawls = int(sys.argv[2])
    prefixes = sys.argv[3:]
    info = json.loads(get("https://index.commoncrawl.org/collinfo.json"))
    crawls = [c for c in info if c["id"].startswith("CC-MAIN-20")][:max_crawls]
    rows = []
    for c in crawls:
        for prefix in prefixes:
            url = f"{c['cdx-api']}?url={quote(prefix, safe='')}&matchType=prefix&output=json&filter=status:200"
            body = get(url)
            if body is None:
                print(f"{c['id']} {prefix}: FAILED", flush=True)
                continue
            n = 0
            for line in body.splitlines():
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                rows.append("\t".join([r.get("url", ""), c["id"], r.get("timestamp", ""), r.get("status", ""),
                                       r.get("filename", ""), r.get("offset", ""), r.get("length", "")]))
                n += 1
            print(f"{c['id']} {prefix}: {n}", flush=True)
            time.sleep(1.5)
        out.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print("DONE", len(rows), flush=True)


if __name__ == "__main__":
    main()
