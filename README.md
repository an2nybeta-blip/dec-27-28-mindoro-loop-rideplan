# Dec 27–28 · Mindoro Loop RidePlan

Tonying Travels RidePlan para sa Mindoro Island Loop (2 araw, big bikes).

- **Day 1 (Dec 27):** Manila 4:00 AM → Batangas → RoRo 7:30 AM → Abra de Ilog → Mamburao → Sablayan → San Jose → Bulalacao → Cabalwa white sand, Mansalay (tulog)
- **Day 2 (Dec 28):** Check-out 11:00 AM → Roxas → Kuta Ruins → Pinamalayan → Calapan → RoRo 5:00 PM → Manila (~9:15 PM)

App (live): https://claude.ai/artifact/NK6TFnubjptQhHytEd7xpt

## Files

| Path | Ano ito |
|---|---|
| `build/build.py` | Lahat ng data ng ride (stops, oras, pins, kainan, RoRo, hotels, SOS, budget). Dito mag-edit. |
| `build/template.html` | Itsura ng app (HTML/CSS/JS). |
| `build/audit.py` | Time-gate audit: km/oras, walang dilim sa bundok, 8h tulog. |
| `build/mkpdf.js` | Gumagawa ng PDF mula sa app (Playwright). |
| `build/itinerary_pdf.py` | Simpleng, malalaking letra na itinerary PDF (pang-senior / pang-print). |
| `build/make_all.sh` | Build lahat: app, `trip.json`, GPX, PDF, at `site/` para sa Netlify. |
| `build/img/` | Screenshots para sa GCash travel insurance guide. |
| `site/` | Netlify config at OG image. Ang `index.html`, PDF at GPX ay ginagawa ng build. |
| `messages.md`, `mindoro-loop-brief.md`, `mindoro-loop-AUDIT.md` | Lumang notes at audit (Dec 8–9 version ng ruta; ang final ay nasa `build/build.py`). |

## Build

Kailangan: Python 3, Node, at Playwright + Chromium.

```bash
./build/make_all.sh
```

Output (hindi naka-commit): `mindoro-loop-ride.html`, `mindoro-loop-ride.pdf`, `day-1.gpx`, `day-2.gpx`, `trip.json`, `site/index.html`.
