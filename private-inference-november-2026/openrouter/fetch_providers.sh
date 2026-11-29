#!/bin/bash
# Fetch every OpenRouter provider page listed by /api/v1/providers into raw/providers/<slug>.html
cd "$(dirname "$0")"
curl -sf https://openrouter.ai/api/v1/providers -o raw/providers.json
python3 -c "import json;[print(p['slug']) for p in json.load(open('raw/providers.json'))['data']]" > raw/slugs.txt
xargs -P 6 -I{} curl -sf -o raw/providers/{}.html https://openrouter.ai/provider/{} < raw/slugs.txt
