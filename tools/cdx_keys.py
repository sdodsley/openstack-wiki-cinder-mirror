"""Look up every Wayback capture for a list of wiki page keys and write a manifest.

Usage: python -I cdx_keys.py <keys.txt> <manifest-out.tsv> [workers]
Each key is the part after https://wiki.openstack.org/wiki/ .
Manifest line: page-key <TAB> timestamp <TAB> original-url <TAB> digest
"""
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote

UA = "Mozilla/5.0 (archive-research-script)"


def lookup(key):
    path = key[len("_oldstyle/"):] if key.startswith("_oldstyle/") else "wiki/" + key
    target = quote("wiki.openstack.org/" + path, safe="")
    url = ("https://web.archive.org/cdx/search/cdx?url=" + target +
           "&output=txt&fl=original,timestamp,statuscode,mimetype,length,digest&filter=statuscode:200")
    for attempt in range(1, 7):
        proc = subprocess.run(["curl", "-s", "-A", UA, "--max-time", "90", "-w", "\n%{http_code}", url],
                              capture_output=True, text=True, encoding="utf-8", errors="replace")
        body, _, code = proc.stdout.rpartition("\n")
        if code.strip() == "200" and "<html" not in body.lower():
            rows = {}
            for line in body.splitlines():
                p = line.split(" ")
                if len(p) >= 6 and "html" in p[3]:
                    if p[5] not in rows or p[1] < rows[p[5]][0]:
                        rows[p[5]] = (p[1], p[0])
            return key, [f"{key}\t{ts}\t{orig}\t{dg}" for dg, (ts, orig) in rows.items()]
        time.sleep(6 * attempt)
    return key, None


def main():
    keys = [k.strip() for k in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if k.strip()]
    workers = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    lines, failed, empty = [], [], 0
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for key, rows in pool.map(lookup, keys):
            if rows is None:
                failed.append(key)
            elif not rows:
                empty += 1
            else:
                lines.extend(rows)
    Path(sys.argv[2]).write_text("\n".join(sorted(lines)) + "\n", encoding="utf-8")
    print(f"keys: {len(keys)}  captures: {len(lines)}  no-captures: {empty}  lookup-failed: {len(failed)}")
    for k in failed:
        print("FAILED", k)


if __name__ == "__main__":
    main()
