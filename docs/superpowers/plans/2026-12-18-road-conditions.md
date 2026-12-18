# Road conditions: "Check roads" button — plan

Date: 2026-12-18 · Repo: `winter-roadtrip-2026` · Status: steps 1–7 done on feat/road-conditions; waiting on G4 (going live)

## Goal

One **Check roads** button on the map. On click, the page reads official sources live, then
colors the road segments and stops on the map: green open, amber chains or alert, red closed,
gray "could not read". Sequoia first and in full; the rest of the route gets the official
sources that a static page can read.

## What was verified today (fetch from the live site in a real browser)

| Source | Covers | Browser can read it? | Key needed |
|---|---|---|---|
| NPS Sequoia road-conditions page | 6 Generals Hwy segments, Hwy 180, side roads | Yes (CORS open), 63 KB HTML | No |
| NPS alerts API | Park alerts: seki, grca, pefo, glca, lake, deva, muwo | Yes | DEMO_KEY works (limit 10 calls/hour per viewer) |
| Caltrans chain controls (D1, D2, D3, D6, D8, D9, D10) | Chain stations with coordinates, e.g. SR-180, SR-190, US-101, I-5 | Yes (CORS open) | No |
| Caltrans D4 (Bay Area), D5 (Big Sur) | — | Returned 500 today | — |
| NWS active alerts by point | Winter storm, snow, ice, high surf at every stop, all states | Yes | No |
| ADOT, Nevada, Oregon 511 | State road closures | Not checked; expected to need registered keys | Probably |

Notes:
- SR-198 (the road into Sequoia from Three Rivers) has no Caltrans chain station; inside the
  park the NPS page is the source.
- 35 archived winter snapshots of the NPS page (2023–2026) show four status wordings: OPEN;
  OPEN – ACTIVE ALERT (chains required); CLOSED; PARTIAL CLOSURE. Saved as test fixtures.

## Design

- **Sequoia layer.** Draw the Generals Highway cut at the NPS segment ends (Ash Mountain,
  Hospital Rock, Wolverton jct, Wuksachi, Montecito, Quail Flat, Hwy 180 jct) and the Hwy 180
  segments. Rows are matched to segments by name, never by position; any unmatched row is
  listed, never dropped.
- **Classify** each status by keyword: CLOSED → red; CHAIN / ACTIVE ALERT / PARTIAL → amber;
  OPEN → green; anything else → amber "unknown wording". Always show the official text
  verbatim in the popup.
- **Verdict first.** A banner: "Your Sequoia route (Ash Mountain → Giant Forest): OPEN / CHAINS
  REQUIRED / CLOSED", then the per-segment colors.
- **Rest of the route.** Caltrans chain stations near the route as colored dots; NWS winter
  alerts and NPS park alerts as badges on stop cards; link-outs to ADOT 511, NV Roads,
  Oregon TripCheck and QuickMap for D4/D5.
- **Fail closed.** If a fetch or parse fails: gray "could not read", the hotline
  (559) 565-3341, and the official link. Every result shows the time it was fetched.
- No backend, no stored data: each click fetches fresh.

## Decisions for Sid

1. **Scope of "others":** Sequoia in full + Caltrans chain stations + NWS winter alerts at
   every stop + NPS alerts for the 7 parks + link-outs for AZ/NV/OR. (Recommended.)
2. **NPS alerts key:** DEMO_KEY (no sign-up, 10 calls/hour per viewer; one click = one call)
   or your own free key (sign-up with your email; it would sit in the public repo).
   DEMO_KEY recommended.
3. **Branch:** build on `feat/road-conditions`; merging into `gh-pages` (= going live) only on
   your word.

## Gates

| Gate | Rule |
|---|---|
| G1 Go-ahead | You approve this plan and the two decisions. |
| G2 Fixtures | The parser classifies all 35 archived snapshots, including the CLOSED and chains cases, with no unmatched rows unflagged. |
| G3 Local check | Button works on desktop and 375 px phone; a forced fetch failure shows gray + hotline; no console errors. |
| G4 Publish | Your word before merging into `gh-pages`. |
| G5 Live check | The live link passes G3. |

## Steps

- [x] 1. Save the 35 NPS snapshots as fixtures in `tools/fixtures/seki/`
- [x] 2. Write `roads.js`: fetchers (NPS page, NPS alerts, Caltrans, NWS) and the classifier
- [x] 3. Fixture test `tools/test_roads.mjs` (runs the classifier on every snapshot) — G2
- [x] 4. Sequoia segment geometry from OSRM, cut at the NPS segment ends (`tools/build_roads.py` → `roads_geo.js`)
- [x] 5. Button, verdict banner, map coloring, popups, stop-card badges in `index.html`
- [x] 6. Local check, desktop + phone, forced-failure case — G3
- [x] 7. Commit on `feat/road-conditions`, push the branch — then G4
- [ ] 8. After your word: merge into `gh-pages`, check the live link — G5
