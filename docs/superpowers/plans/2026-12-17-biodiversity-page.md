# Plants along the route: biodiversity page (2026-12-17)

**Goal:** a new page, `plants.html`, opened from one "Biodiversity" pill in the header of the trip map. It shows the plants Dad can actually see in late December along the route, each with a photo, a short description, and where to see it, on an interactive map. `index.html` stays as it is apart from the pill.

## Decisions (defaults; change any at the review gate)

- **Scope:** plants first. Each region gets one short "also look for" line (for example, the wintering monarchs at Natural Bridges), nothing more.
- **Season:** only what shows in late December: conifers, evergreens, cacti, yuccas, bark, mosses and ferns, and the few winter bloomers. No spring wildflower lists.
- **Shape:** separate `plants.html` with a back pill to the trip map. Same fonts, colors, and dark mode as the trip map.
- **Page layout:** Leaflet map with the route line and one pin per plant spot, colored by region. Region filter pills. A card per plant: photo with credit, common and scientific name, two-sentence description, "what you'll see in December", where to see it (trail or overlook, linked to the trip stop), and a Google Maps link.
- **Data pattern:** `tools/build_plants.py` writes `plants.js`, like `build_stops.py` writes `stops.js`. Nothing hand-edited.
- **Photos:** Wikimedia Commons only, every file checked through the Commons API (exists, shows that species, license and author captured).

## Research fan-out: 7 agents, one per ecoregion

| Agent | Stops covered |
|---|---|
| High Plains and Colorado Plateau south | Lubbock, the drive west, Petrified Forest, Flagstaff |
| Grand Canyon and Glen Canyon | Grand Canyon South Rim, Horseshoe Bend, Page, The Wave / Toadstools |
| Mojave | Lake Mead, Las Vegas, Red Rock Canyon, Death Valley |
| Southern Sierra and Central Valley | Bakersfield, Sequoia |
| Central coast to Marin | Big Sur, Natural Bridges, Pacifica, San Francisco, Muir Woods |
| Redwood coast and Oregon coast | The coast drive north on US-101: Mendocino, the Humboldt and Del Norte redwoods, the Oregon coast to Cannon Beach |
| Portland week and Oregon day trips | The biggest region (Dec 26 to Jan 2 in Oregon): Portland gardens and arboretums with holiday hours, Forest Park, Columbia Gorge, Mt. Hood, Silver Falls, Willamette Valley; 12–15 plants |

Each agent returns the same JSON: region, stop, common name, scientific name, where to see it (place name + lat/lon), December visibility, a two-sentence description, a fun fact, source URL (NPS species lists, iNaturalist research-grade observations in Dec/Jan, university or botanical-garden pages), and 1–2 candidate Commons file titles. Target: 6–10 plants per region (12–15 for the Portland week), about 55 in all.

## Steps

- [x] 1. Approve this plan (gate)
- [x] 2. Research: 7 agents in parallel
- [x] 3. Merge, de-duplicate, check every Commons photo through the API
- [x] 4. Write `tools/build_plants.py` → `plants.js`
- [x] 5. Build `plants.html` and add the pill to `index.html`
- [x] 6. Verify locally: desktop, phone width, dark mode, every image loads, no console errors, `index.html` diff is the pill only
- [x] 7. Commit on a feature branch `feat/biodiversity`, push that branch
- [ ] 8. Gate: Sid says go → merge into `gh-pages` and push (this makes it live)
