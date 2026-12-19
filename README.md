# Winter Road Trip 2026

Family itinerary map: Lubbock, TX to Portland, OR, Dec 20 to Jan 2.

Open the site: https://royshidhartho.github.io/winter-roadtrip-2026/

To change a stop, date, or note, edit `tools/build_stops.py`, run `python3 tools/build_stops.py`, and commit `stops.js`.

Photos are hotlinked from Wikimedia Commons with credit and license shown under each. Weather uses typical late-December values, replaced by an Open-Meteo forecast when the date is within 16 days.

The Biodiversity page (`plants.html`) lists plants to see in late December along the route. To change a plant, edit its region file in `tools/plants_research/`, run `python3 tools/build_plants.py` (it re-checks every photo on Wikimedia Commons), and commit `plants.js`.

The "Show top spots" button adds optional extra stops (top picks and if-time spots per day) to the map and list. To change one, edit `tools/build_spots.py`, run `python3 tools/build_spots.py`, and commit `spots.js`.
