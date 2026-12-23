#!/bin/bash
# Usage: fetch_files.sh <cdx-images.txt> <dest-dir>
# Downloads non-thumbnail uploads listed in a CDX listing (original bytes via id_).
list="$1"; dest="$2"
UA="Mozilla/5.0 (archive-research-script)"
mkdir -p "$dest"
grep -v "/thumb/" "$list" | while read -r orig ts rest; do
  name=$(basename "$orig" | sed -e 's/%28/(/g' -e 's/%29/)/g')
  out="$dest/$name"
  if [ -s "$out" ]; then echo "have $name"; continue; fi
  for attempt in 1 2 3 4; do
    code=$(curl -s -L -A "$UA" --max-time 240 -o "$out.part" -w "%{http_code}" "https://web.archive.org/web/${ts}id_/${orig}")
    if [ "$code" = "200" ] && [ -s "$out.part" ]; then mv "$out.part" "$out"; echo "ok   $name ($(wc -c < "$out") bytes)"; break; fi
    echo "retry $name (http $code)"; sleep $((attempt * 10))
  done
  sleep 1
done
