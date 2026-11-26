#!/usr/bin/env bash
# Runs on Vercel at every deploy.
# 1. Regenerates the 14 site folders from content/sites/*.json (Decap CMS writes there)
# 2. Regenerates admin/config.yml from the same data
# 3. Assembles public/ — the directory Vercel actually serves
set -e
cd "$(dirname "$0")"

echo "--- rebuilding sites from content JSON ---"
python3 _source/build.py

echo "--- regenerating Decap config ---"
python3 tools/gen_decap_config.py

echo "--- assembling public/ ---"
rm -rf public
mkdir -p public

# the 14 business sites + the showcase hub
for d in kaldis-koffee oporto-grill authentic-taste terracotta afrilodge diana-hotel \
         glow-salon-spa mas-beauty-hair upstyle-concept pamper-palace-spa \
         lucky-pharmacy shine-pharmaceuticals tripologic-mining ipcll showcase; do
  cp -r "$d" "public/$d"
done

# root entry point and the CMS
cp index.html public/
cp -r admin public/admin
cp -r content public/content

echo "--- public/ assembled: $(find public -type f | wc -l) files ---"
