"""Report raw captures that are not plain HTML; gunzip the gzip ones in place.

Usage: python -I check_raw.py <archive-dir> [--fix]
With --fix: gzip files are decompressed in place; other non-HTML files are renamed to *.bad
so that the fetcher downloads them again.
"""
import gzip
import sys
from pathlib import Path


def main():
    arch = Path(sys.argv[1])
    fix = "--fix" in sys.argv
    total = gz = other = 0
    for f in (arch / "raw").glob("*/*.html"):
        total += 1
        data = f.read_bytes()
        if data[:2] == b"\x1f\x8b":
            gz += 1
            if fix:
                try:
                    f.write_bytes(gzip.decompress(data))
                except Exception as exc:  # noqa: BLE001
                    print("gunzip failed", f, exc)
                    f.rename(f.with_suffix(".bad"))
            continue
        head = data[:3000].lower()
        if b"<html" not in head and b"<!doctype" not in head:
            other += 1
            print("not html:", f.parent.name, f.name, data[:12])
            if fix:
                f.rename(f.with_suffix(".bad"))
    print(f"total={total} gzip={gz} other-non-html={other}")


if __name__ == "__main__":
    main()
