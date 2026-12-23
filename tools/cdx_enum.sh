#!/bin/bash
# Usage: cdx_enum.sh <outdir> <label> <url-pattern> [extra-query]
# Queries the Wayback CDX API with retries; rejects HTML error bodies.
outdir="$1"; label="$2"; pattern="$3"; extra="$4"
UA="Mozilla/5.0 (archive-research-script)"
out="$outdir/$label.txt"
for attempt in 1 2 3 4 5 6 7 8; do
  code=$(curl -s -A "$UA" --max-time 170 -o "$out.tmp" -w "%{http_code}" \
    "https://web.archive.org/cdx/search/cdx?url=${pattern}&output=txt&fl=original,timestamp,statuscode,mimetype,length,digest${extra}")
  if [ "$code" = "200" ] && ! grep -q -i -m1 "<html" "$out.tmp"; then
    mv "$out.tmp" "$out"
    echo "$label: OK $(wc -l < "$out") lines (attempt $attempt)"
    exit 0
  fi
  echo "$label: attempt $attempt failed (http $code)" >&2
  sleep $((attempt * 8))
done
rm -f "$out.tmp"
echo "$label: FAILED"
exit 1
