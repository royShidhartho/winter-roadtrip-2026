// Fixture test for the Sequoia road-status parser (gate G2).
// Runs parseSeki on every archived NPS snapshot in tools/fixtures/seki/ and on today's page if
// passed as an argument. Fails if a Generals Highway segment is missing or a status is unread.
// Usage: node tools/test_roads.mjs [extra.html ...]
import {readFileSync, readdirSync} from "node:fs";
import {createRequire} from "node:module";
const require = createRequire(import.meta.url);
const R = require("../roads_parse.js");

const dir = new URL("./fixtures/seki/", import.meta.url);
const files = [...readdirSync(dir).filter(f => f.endsWith(".html")).map(f => new URL(f, dir).pathname), ...process.argv.slice(2)];
const MAIN = ["g1", "g2", "g3", "g4", "g5", "g6"];
let fail = 0;
const seen = {}, unmatchedNames = new Set();

for (const f of files) {
  const html = readFileSync(f, "utf8"), rows = R.parseSeki(html);
  const segs = new Set(rows.map(r => r.seg).filter(Boolean));
  const missing = MAIN.filter(s => !segs.has(s));
  const blank = rows.filter(r => !r.head);
  const name = f.split("/").pop();
  const current = /summary="A table of the conditions of Generals/.test(html);
  if (!current) {
    // Pre-2024 layout: the parser must find nothing, so the page shows "could not read".
    if (segs.size) { fail++; console.log("FAIL", name, "old layout but segments found:", [...segs].join(",")); }
    else console.log("ok  ", name, "old layout → could not read (fail closed)");
    continue;
  }
  if (missing.length || blank.length) { fail++; console.log("FAIL", name, "missing:", missing.join(",") || "-", "blank status:", blank.map(r => r.name).join("; ")); }
  rows.forEach(r => {
    const k = r.level + " | " + r.label + " | " + r.head;
    seen[k] = (seen[k] || 0) + 1;
    if (!r.seg) unmatchedNames.add(r.name);
  });
}
console.log(`\n${files.length} pages, ${fail} failed\n\nStatus wordings seen (count | level | label | official head):`);
Object.entries(seen).sort((a, b) => b[1] - a[1]).forEach(([k, v]) => console.log(String(v).padStart(4), "|", k));
console.log(`\nRows not drawn on the map (shown in the list only): ${unmatchedNames.size}`);
[...unmatchedNames].sort().forEach(n => console.log("  -", n));

// Classifier spot checks on real wordings
const cases = [
  ["OPEN", "", "green"], ["OPEN - ACTIVE ALERT", "all vehicles, including 4WD and AWD, must carry snow traction devices", "amber"],
  ["OPEN—ACTIVE ALERT", "Due to removal of hazard trees there may be traffic delays", "amber"], ["CLOSED", "", "red"],
  ["CLOSED FOR THE WINTER SEASON", "", "red"], ["PARTIAL CLOSURE", "north of Lodgepole is closed", "amber"],
  ["WINTER CLOSURE UNTIL MAY 2026", "", "red"], ["OPEN - CALL AHEAD FOR CONDITIONS", "", "amber"],
  ["TEMPORARILY CLOSED TO VEHICLES DUE TO SNOW AND/OR ICE", "", "red"],
  ["Gated each night.", "", "amber"], ["", "", "amber"]
];
for (const [h, d, want] of cases) { const got = R.classify(h, d).level; if (got !== want) { fail++; console.log("FAIL classify", JSON.stringify(h), got, "want", want); } }
console.log(fail ? `\n${fail} FAILURES` : "\nALL PASS");
process.exit(fail ? 1 : 0);
