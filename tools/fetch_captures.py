"""Download Wayback captures listed in manifests (raw original bytes via the id_ modifier).

Usage: python -I fetch_captures.py <archive-dir> [workers]
Reads <archive-dir>/index/manifest*.tsv, saves <archive-dir>/raw/<safe page key>/<timestamp>.html
and skips files that already exist. The newest capture of every page is fetched first.
Uses curl (it trusts the Windows certificate store).
"""
import re
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

UA = "Mozilla/5.0 (archive-research-script)"
lock = threading.Lock()
stats = {"ok": 0, "failed": 0, "n": 0}
failures = []
backoff_until = [0.0]


def safe(key: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]", "_", key.replace("/", "__"))[:150]


def fetch(url: str, dest: Path) -> str:
    tmp = dest.with_name(dest.name + f".{threading.get_ident()}.part")
    proc = subprocess.run(
        ["curl", "-s", "-L", "-A", UA, "--max-time", "120", "-o", str(tmp), "-w", "%{http_code}", url],
        capture_output=True, text=True,
    )
    code = proc.stdout.strip()
    if code == "200" and tmp.exists() and tmp.stat().st_size > 500:
        head = tmp.read_bytes()[:400].lower()
        if b"temporarily offline" in head or b"504 gateway" in head:
            tmp.unlink()
            return "offline"
        tmp.replace(dest)
        return "ok"
    if tmp.exists():
        tmp.unlink()
    return code if code and code != "000" else f"curl-exit-{proc.returncode}"


def work(job):
    key, ts, orig, dest, total = job
    url = f"https://web.archive.org/web/{ts}id_/{orig}"
    result = "?"
    for attempt in range(1, 6):
        wait = backoff_until[0] - time.time()
        if wait > 0:
            time.sleep(wait)
        result = fetch(url, dest)
        if result in ("ok", "404"):
            break
        if result in ("429", "offline", "503"):
            with lock:
                backoff_until[0] = max(backoff_until[0], time.time() + 30 * attempt)
        else:
            time.sleep(5 * attempt)
    with lock:
        stats["n"] += 1
        if result == "ok":
            stats["ok"] += 1
        else:
            stats["failed"] += 1
            failures.append(f"{key}\t{ts}\t{orig}\t{result}")
        if stats["n"] % 25 == 0:
            print(f"[{stats['n']}/{total}] ok={stats['ok']} failed={stats['failed']}", flush=True)
    time.sleep(0.5)


def main() -> None:
    arch = Path(sys.argv[1])
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    by_page = {}
    pattern = sys.argv[3] if len(sys.argv) > 3 else "manifest*.tsv"
    for mf in sorted((arch / "index").glob(pattern)):
        for line in mf.read_text(encoding="utf-8").splitlines():
            parts = line.split("\t")
            if len(parts) >= 3:
                by_page.setdefault(parts[0], {})[parts[1]] = parts[2]
    first_pass, rest = [], []
    for key, caps in by_page.items():
        ordered = sorted(caps, reverse=True)
        for i, ts in enumerate(ordered):
            d = arch / "raw" / safe(key)
            dest = d / f"{ts}.html"
            if dest.exists():
                continue
            d.mkdir(parents=True, exist_ok=True)
            (first_pass if i == 0 else rest).append([key, ts, caps[ts], dest])
    jobs = first_pass + rest
    for j in jobs:
        j.append(len(jobs))
    print(f"to fetch: {len(jobs)} (newest-per-page first: {len(first_pass)})", flush=True)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(work, jobs))
    (arch / "index" / ("fetch_failures_" + pattern.replace("*", "all") + ".txt")).write_text(
        "\n".join(failures) + ("\n" if failures else ""), encoding="utf-8")
    print(f"DONE ok={stats['ok']} failed={stats['failed']} total={len(jobs)}", flush=True)


if __name__ == "__main__":
    main()
