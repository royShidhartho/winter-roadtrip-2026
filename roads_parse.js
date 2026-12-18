// Road-status parsing and classification. Pure functions: used by the page (roads.js)
// and by the fixture test (tools/test_roads.mjs). No network access here.
(function (root) {
  const ENT = {amp:"&", lt:"<", gt:">", quot:'"', "#39":"'", nbsp:" ", ndash:"–", mdash:"—", rsquo:"’", lsquo:"‘", rdquo:"”", ldquo:"“"};
  const unent = s => s.replace(/&(#x?[0-9a-f]+|\w+);/gi, (m, e) => {
    if (e[0] === "#") { const n = e[1] === "x" || e[1] === "X" ? parseInt(e.slice(2), 16) : parseInt(e.slice(1), 10); return isNaN(n) ? m : String.fromCodePoint(n); }
    return ENT[e.toLowerCase()] ?? m;
  });
  const text = h => unent(h.replace(/<br\s*\/?>/gi, " ").replace(/<\/p>/gi, " ").replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ").trim();
  const firstStrong = h => { const m = h.match(/<(strong|b)\b[^>]*>([\s\S]*?)<\/\1>/i); return m ? text(m[2]) : ""; };

  // Segments the map draws. Each NPS row is matched by words in its name, never by position.
  const SEGMENTS = [
    {id:"g1", road:"Generals Hwy", name:"Ash Mountain entrance to Hospital Rock", match:n => /ash mountain|198 entrance/.test(n)},
    {id:"g2", road:"Generals Hwy", name:"Hospital Rock to Wolverton Rd (Giant Forest)", match:n => /^hospital rock/.test(n)},
    {id:"g3", road:"Generals Hwy", name:"Wolverton Rd to Wuksachi Lodge (Lodgepole)", match:n => /wolverton/.test(n) && /wuksachi|lodgepole/.test(n)},
    {id:"g4", road:"Generals Hwy", name:"Wuksachi Lodge to Montecito Sequoia Lodge", match:n => /wuksachi|lodgepole/.test(n) && /montecito/.test(n)},
    {id:"g5", road:"Generals Hwy", name:"Montecito Sequoia Lodge to Quail Flat", match:n => /montecito/.test(n) && /quail/.test(n)},
    {id:"g6", road:"Generals Hwy", name:"Quail Flat to Hwy 180 (Grant Grove)", match:n => /quail/.test(n) && /180|grant/.test(n)},
    {id:"h1", road:"Hwy 180", name:"Big Stump entrance to Hume Lake Rd", match:n => /big stump/.test(n)},
    {id:"h2", road:"Hwy 180", name:"Hume Lake Rd to Cedar Grove", match:n => /hume lake/.test(n) && /roads? end|cedar/.test(n)},
    {id:"wol", road:"Wolverton Rd", name:"Wolverton Road (Sherman Tree access)", match:n => /^wolverton road$/.test(n)},
    {id:"sherman", road:"Sherman Tree", name:"Sherman Tree parking", match:n => /sherman tree main trail/.test(n)}
  ];
  // The family's route on the Sequoia day: Ash Mountain up to Giant Forest and the Sherman Tree.
  const ROUTE = ["g1", "g2", "wol", "sherman"];

  // Status → level. red closed, amber chains / alert / partial / unknown wording, green open.
  function classify(head, detail) {
    const h = (head || "").toUpperCase(), all = (h + " " + (detail || "")).toUpperCase();
    if (/PARTIAL/.test(h)) return {level:"amber", label:"Partly closed"};
    if (/CLOSED|CLOSURE/.test(h) && !/^OPEN/.test(h)) return {level:"red", label:"Closed"};
    if (/^OPEN/.test(h)) {
      if (/CHAIN|TRACTION|SNOW TIRE/.test(all)) return {level:"amber", label:"Chains required"};
      if (/ALERT|CAUTION|DELAY|CALL AHEAD/.test(h)) return {level:"amber", label:"Open with alert"};
      return {level:"green", label:"Open"};
    }
    return {level:"amber", label:"Check wording"};
  }

  // NPS Sequoia road-conditions page → rows. Unmatched rows are kept with seg: null.
  function parseSeki(html) {
    const rows = [], tables = html.match(/<table\b[^>]*summary="[^"]*(road|highway|generals)[^"]*"[\s\S]*?<\/table>/gi) || [];
    tables.forEach(t => {
      const table = (t.match(/summary="([^"]*)"/i) || [])[1] || "";
      (t.match(/<tr\b[\s\S]*?<\/tr>/gi) || []).forEach(tr => {
        const cells = tr.match(/<td\b[\s\S]*?<\/td>/gi);
        if (!cells || cells.length < 2) return;
        const name = firstStrong(cells[0]) || text(cells[0]).split(/\s{2,}/)[0];
        if (!name || /^see the .* table above/i.test(text(cells[1]))) return; // cross-reference rows
        const head = firstStrong(cells[1]) || text(cells[1]).split(". ")[0];
        const full = text(cells[1]), detail = full.startsWith(head) ? full.slice(head.length).trim() : full;
        const n = name.toLowerCase().replace(/[–—]/g, "-").replace(/\s+/g, " ").trim();
        const seg = SEGMENTS.find(s => s.match(n));
        rows.push({table, name, head, detail, seg: seg ? seg.id : null, ...classify(head, detail)});
      });
    });
    return rows;
  }

  const RANK = {green:0, amber:1, gray:2, red:3};
  const worst = levels => levels.reduce((a, b) => RANK[b] > RANK[a] ? b : a, "green");

  // Caltrans chain-control status code → level.
  function caltrans(code) {
    const c = String(code || "").toUpperCase();
    if (c === "R-0") return {level:"green", label:"No chain controls"};
    if (/CLOSED/.test(c)) return {level:"red", label:"Road closed"};
    if (/^R-[123]/.test(c)) return {level:"amber", label:"Chain control " + c};
    return {level:"amber", label:"Status " + (c || "unknown")};
  }

  const api = {SEGMENTS, ROUTE, classify, parseSeki, worst, caltrans, text};
  if (typeof module === "object" && module.exports) module.exports = api; else root.ROADPARSE = api;
})(this);
