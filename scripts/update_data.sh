#!/usr/bin/env bash
# Rebuild meta.json and st/ from the kt-data repo (https://github.com/matijamandurov/kt-data).
# The kt-data maintainer asks that we use this repo instead of scraping the site.
set -euo pipefail
cd "$(dirname "$0")/.."
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
curl -fsSL --retry 4 --retry-delay 10 \
  https://raw.githubusercontent.com/matijamandurov/kt-data/main/data.json.gz -o "$tmp/data.json.gz"
python3 scripts/build_meta.py "$tmp/data.json.gz" meta.json
python3 scripts/build_players.py "$tmp/data.json.gz" st
