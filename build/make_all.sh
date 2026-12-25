#!/usr/bin/env bash
# Build everything: app (HTML), trip.json, GPX, PDF, and the Netlify site copy (no "claude" meta tags).
set -euo pipefail
cd "$(dirname "$0")"
python3 build.py
python3 audit.py ../trip.json | tail -1
node mkpdf.js
python3 itinerary_pdf.py
OG_IMAGE=https://mindoro-loop-2026.netlify.app/og.png python3 build.py >/dev/null
python3 - <<'PY'
import re
s = open('../mindoro-loop-ride.html').read()
open('../site/index.html', 'w').write(re.sub(r'<meta[^>]*claude[^>]*>', '', s))
PY
cp ../mindoro-loop-ride.pdf ../day-1.gpx ../day-2.gpx ../site/
python3 build.py >/dev/null
echo "done: mindoro-loop-ride.html, mindoro-loop-ride.pdf, mindoro-loop-itinerary.pdf, day-1.gpx, day-2.gpx, site/"
