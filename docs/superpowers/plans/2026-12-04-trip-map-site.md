# Winter road trip map site — plan (2026-12-04)

**Goal:** a public, phone-friendly GitHub Pages site the family opens to follow the Dec 21 – Jan 2 trip: an interactive map of every stop with dates, expected weather, photos, and what colors to wear.

## Decisions

- Photos: openly licensed (Wikimedia Commons / NPS) with credits, plus a "Photos on Google Maps" button per stop. No Google API key.
- Public repo `royShidhartho/winter-roadtrip-2026`, site at `royshidhartho.github.io/winter-roadtrip-2026`. Airbnbs at city level only: no addresses, listing photos, or faces.
- Leave Lubbock early Dec 21. Oregon base: Portland area, Dec 26 – Jan 2, fly out of PDX Jan 2.

## Day-by-day (stays from the Airbnb screenshot)

| Day | Route | Sleep |
|---|---|---|
| Dec 21 | Lubbock → Petrified Forest → Flagstaff | Flagstaff |
| Dec 22 | Grand Canyon → Horseshoe Bend → Page (1501 Coppermine Rd) → The Wave / Kanab → Lake Mead → Las Vegas | North Las Vegas |
| Dec 23 | Red Rock Canyon → Death Valley → Bakersfield | Bakersfield |
| Dec 24 | Sequoia day trip | Bakersfield |
| Dec 25 | Big Sur → Natural Bridges (Santa Cruz) → Pacifica | Pacifica |
| Dec 26 | San Francisco → Muir Woods → drive to Portland | Portland area |
| Dec 27 – Jan 1 | Oregon week (optional day trips: Columbia Gorge, Cannon Beach, Mt. Hood) | Portland area |
| Jan 2 | Fly out of PDX | |

## Flags shown on the site (not silently changed)

- **Dec 22 is overloaded:** about 8.5 hours of driving with under 10 hours of daylight, before any stops.
- **The Wave** needs a lottery permit and is a 6-mile hike; shown as "permit required".
- **Sequoia** in late December: tire chains may be required, roads can close.
- Day assignments for stops without a stay are my proposal; the stop order within California follows geography.

## Design

- One static page: Leaflet map + OpenStreetMap tiles, route line, numbered pins colored by day, day filter, and a card per stop.
- Card: date, late-December normal high/low and conditions (live Open-Meteo forecast replaces it once the date is within range), 2–3 photos with credits, Google Maps link, 3–4 clothing color swatches chosen to contrast with the backdrop, with a one-line reason.
- All content in one `stops.json`, so dates and stops are easy to change.

## Steps

- [ ] 1. Research: coordinates, what 1501 Coppermine Rd is, Wave permit rules, Sequoia winter rules, late-December climate normals, licensed photos
- [ ] 2. Write `stops.json` (18 stops + Portland)
- [ ] 3. Build `index.html` (map, day filter, cards, weather, swatches)
- [ ] 4. Check locally: every pin, photo, and link; phone width; live-forecast call
- [ ] 5. Create public repo, push branch `gh-pages`, enable Pages (privacy check first)
- [ ] 6. Check the live URL on desktop and phone size

## Gates

- **G1 Go-ahead:** Owner approves this plan.
- **G2 Local check:** all pins and photos load, no console errors, usable at 375 px.
- **G3 Privacy:** no addresses, faces, listing photos, or personal email in the repo.
- **G4 Live check:** the public URL passes the same checks as G2.
