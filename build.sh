#!/usr/bin/env bash
# Runs on Vercel at every deploy.
# Regenerates site HTML from content/sites/*.json so Decap CMS commits
# take effect without anyone touching Python.
set -e
cd "$(dirname "$0")"
echo "--- rebuilding sites from content JSON ---"
python3 _source/build.py
echo "--- regenerating Decap config ---"
python3 tools/gen_decap_config.py
echo "--- done ---"
