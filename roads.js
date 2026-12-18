// "Check roads": reads official sources live on each click and shows them on the map and stop cards.
// Sources: NPS Sequoia road-conditions page, NPS park alerts API, Caltrans chain controls, NWS alerts.
// Uses map, STOPS, LEGS, cards from the page script; parsing lives in roads_parse.js.
{
const RP = window.ROADPARSE;
const COL = {green:"#1f8a3b", amber:"#d18a00", red:"#c0362c", gray:"#7b8783"};
const WORD = {green:"Open", amber:"Use caution", red:"Closed", gray:"Could not read"};
const SEKI_URL = "https://www.nps.gov/seki/planyourvisit/road-conditions.htm";
const HOTLINE = "(559) 565-3341";
const PARKS = {pefo:[2], grca:[4], glca:[5, 6], lake:[8], deva:[11], seki:[13], muwo:[18]};
const NPS_KEY = "DEMO_KEY"; // free shared key: about 10 calls an hour per viewer; one click = one call
// D4 (Bay Area) and D5 (Big Sur) publish no chain-control feed (HTTP 500); QuickMap covers them.
const CT_DISTRICTS = ["01", "02", "03", "06", "08", "09", "10"];
const LINKS = [
  ["Arizona road conditions (AZ 511)", "https://az511.com/"],
  ["Nevada road conditions (NV Roads)", "https://www.nvroads.com/"],
  ["California road conditions (Caltrans QuickMap)", "https://quickmap.dot.ca.gov/"],
  ["Oregon road conditions (TripCheck)", "https://www.tripcheck.com/"],
  ["Sequoia road conditions (NPS)", SEKI_URL]
];
const e = s => String(s ?? "").replace(/[&<>"']/g, m => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[m]));
const dot = lv => `<i class="rdot" style="background:${COL[lv]}"></i>`;
const tm = d => d.toLocaleTimeString([], {hour:"numeric", minute:"2-digit"});

const btn = document.getElementById("chkroads"), panel = document.getElementById("roads");
const layer = L.layerGroup().addTo(map);

async function get(url, kind) {
  const ctl = new AbortController(), t = setTimeout(() => ctl.abort(), 20000);
  try {
    const r = await fetch(url, {signal: ctl.signal, cache: "no-store"});
    if (!r.ok) throw new Error("HTTP " + r.status);
    return kind === "json" ? await r.json() : await r.text();
  } finally { clearTimeout(t); }
}

// km distance from point p to segment ab (equirectangular, fine at this scale)
function segDist(p, a, b) {
  const k = Math.cos(p[0] * Math.PI / 180), X = q => [(q[1] - p[1]) * k * 111.3, (q[0] - p[0]) * 111.3];
  const [ax, ay] = X(a), [bx, by] = X(b), dx = bx - ax, dy = by - ay, L2 = dx * dx + dy * dy;
  const t = L2 ? Math.max(0, Math.min(1, -(ax * dx + ay * dy) / L2)) : 0;
  return Math.hypot(ax + t * dx, ay + t * dy);
}
const nearRoute = (lat, lon, km) => LEGS.some(l => { for (let i = 1; i < l.line.length; i++) if (segDist([lat, lon], l.line[i - 1], l.line[i]) < km) return true; return false; });

// ---- sources -------------------------------------------------------------
async function seki() {
  const rows = RP.parseSeki(await get(SEKI_URL, "text"));
  if (!rows.some(r => r.seg && r.seg[0] === "g")) throw new Error("page layout changed");
  return rows;
}
async function caltrans() {
  const res = await Promise.allSettled(CT_DISTRICTS.map(d => get(`https://cwwp2.dot.ca.gov/data/d${+d}/cc/ccStatusD${d}.json`, "json")));
  const ok = [], bad = [];
  res.forEach((r, i) => r.status === "fulfilled" ? ok.push(...(r.value.data || [])) : bad.push("D" + +CT_DISTRICTS[i]));
  if (!ok.length) throw new Error("no district answered");
  const st = ok.map(x => x.cc).filter(c => c && c.inService !== "false").map(c => ({
    lat: +c.location.latitude, lon: +c.location.longitude, route: c.location.route, place: c.location.locationName,
    near: c.location.nearbyPlace, dir: c.location.direction, code: c.statusData.status, text: c.statusData.statusDescription,
    when: c.statusData.statusTimestamp ? c.statusData.statusTimestamp.statusDate + " " + c.statusData.statusTimestamp.statusTime : "",
    ...RP.caltrans(c.statusData.status)
  })).filter(s => s.lat && nearRoute(s.lat, s.lon, 4));
  return {stations: st, missing: bad};
}
async function nws() {
  const out = {};
  const res = await Promise.allSettled(STOPS.map(s => get(`https://api.weather.gov/alerts/active?point=${s.lat.toFixed(4)},${s.lon.toFixed(4)}`, "json")));
  let okN = 0;
  res.forEach((r, i) => {
    if (r.status !== "fulfilled") return; okN++;
    out[STOPS[i].n] = (r.value.features || []).map(f => f.properties).filter(p => p.status === "Actual").map(p => ({
      id: p.id, event: p.event, headline: p.headline, ends: p.ends || p.expires, sev: p.severity,
      level: /Warning/.test(p.event) ? "red" : "amber"
    }));
  });
  if (!okN) throw new Error("no answer");
  return {byStop: out, failed: res.length - okN};
}
async function npsAlerts() {
  const d = await get(`https://developer.nps.gov/api/v1/alerts?parkCode=${Object.keys(PARKS).join(",")}&limit=100&api_key=${NPS_KEY}`, "json");
  if (!d || !Array.isArray(d.data)) throw new Error(d && d.error ? d.error.code : "bad answer");
  const by = {};
  d.data.forEach(a => (by[a.parkCode] ||= []).push({title: a.title, cat: a.category, url: a.url, desc: a.description,
    level: /Closure|Danger/.test(a.category) ? "red" : /Caution/.test(a.category) ? "amber" : "info"}));
  return by;
}

// ---- drawing -------------------------------------------------------------
function failBox(what, url, extra) {
  return `<div class="rfail">${dot("gray")}<b>Could not read ${e(what)}.</b> ${extra || ""} <a href="${e(url)}" target="_blank" rel="noopener">Open the official page</a>.</div>`;
}

function drawSeki(rows, err) {
  if (err) {
    Object.values(ROADGEO).forEach(line => L.polyline(line, {color: COL.gray, weight: 7, opacity: .9, dashArray: "6 6"}).addTo(layer)
      .bindPopup(`<b>Could not read the NPS page.</b><br>Call ${HOTLINE} (press 1, then 1).`));
    return `<div class="verdict" style="--c:${COL.gray}"><span>Sequoia day trip route</span><b>Could not read</b>
      <p>The NPS page did not load or its layout changed. Call the road hotline ${HOTLINE} (press 1, then 1), or <a href="${SEKI_URL}" target="_blank" rel="noopener">open the official page</a>.</p></div>`;
  }
  const bySeg = {}; rows.forEach(r => { if (r.seg) bySeg[r.seg] = r; });
  const mine = RP.ROUTE.map(id => bySeg[id]).filter(Boolean);
  const v = mine.length >= 2 ? RP.worst(mine.map(r => r.level)) : "gray";
  const verdictWord = v === "green" ? "Open" : v === "red" ? "Closed" : v === "gray" ? "Could not read" : (mine.find(r => r.level === "amber") || {}).label || "Use caution";
  Object.entries(ROADGEO).forEach(([id, line]) => {
    const r = bySeg[id], lv = r ? r.level : "gray";
    L.polyline(line, {color: "#fff", weight: 9, opacity: .9}).addTo(layer);
    L.polyline(line, {color: COL[lv], weight: 6, opacity: 1, dashArray: lv === "gray" ? "6 6" : null}).addTo(layer)
      .bindPopup(r ? `<b>${e(r.name)}</b><br><span style="color:${COL[lv]};font-weight:700">${e(r.head)}</span>${r.detail ? "<br>" + e(r.detail) : ""}<br><small>NPS, as of check time</small>`
                   : `<b>${e(RP.SEGMENTS.find(s => s.id === id).name)}</b><br>Not listed on the NPS page today.`);
  });
  const seg = r => `<li>${dot(r.level)}<span><b>${e(r.name)}</b> <span class="rhead" style="color:${COL[r.level]}">${e(r.head)}</span>${r.detail ? `<br><span class="rdet">${e(r.detail)}</span>` : ""}</span></li>`;
  const drawn = rows.filter(r => r.seg), other = rows.filter(r => !r.seg);
  return `<div class="verdict" style="--c:${COL[v]}"><span>Sequoia day trip route: Ash Mountain entrance to Giant Forest and the Sherman Tree</span><b>${e(verdictWord)}</b>
      <p>${mine.map(r => `${dot(r.level)}${e(r.name)}: ${e(r.head)}`).join("<br>")}</p>
      <button class="btn small" id="showseki">Show Sequoia roads on the map</button></div>
    <details class="rsec" open><summary>Sequoia and Kings Canyon roads (${drawn.length} on the map)</summary><ul class="rlist">${drawn.map(seg).join("")}</ul></details>
    <details class="rsec"><summary>Other park roads (${other.length})</summary><ul class="rlist">${other.map(seg).join("")}</ul></details>`;
}

function drawCaltrans(res, err) {
  if (err) return `<h3>California chain controls</h3>` + failBox("Caltrans chain controls", "https://quickmap.dot.ca.gov/");
  const act = res.stations.filter(s => s.level !== "green");
  res.stations.forEach(s => {
    L.circleMarker([s.lat, s.lon], {radius: s.level === "green" ? 4 : 8, color: "#fff", weight: 1.5, fillColor: COL[s.level], fillOpacity: 1})
      .addTo(layer).bindPopup(`<b>${e(s.route)} ${e(s.dir)}</b>, ${e(s.place)} (${e(s.near)})<br><span style="color:${COL[s.level]};font-weight:700">${e(s.label)}</span><br>${e(s.text)}<br><small>Caltrans, status since ${e(s.when)}</small>`);
  });
  return `<h3>California chain controls</h3><p class="rsum">${act.length ? `${dot("amber")}<b>${act.length} chain control${act.length > 1 ? "s" : ""} or closure${act.length > 1 ? "s" : ""}</b> near the route.` : `${dot("green")}No chain controls at the ${res.stations.length} Caltrans stations near the route.`}
    ${res.missing.length ? ` Caltrans did not answer for ${e(res.missing.join(", "))}.` : ""}
    Caltrans has no chain-control feed for the Bay Area and Big Sur: check <a href="https://quickmap.dot.ca.gov/" target="_blank" rel="noopener">QuickMap</a> there.
    SR-198 into Sequoia has no Caltrans station; the NPS status above covers it.</p>
    ${act.length ? `<ul class="rlist">${act.map(s => `<li>${dot(s.level)}<span><b>${e(s.route)}</b> ${e(s.place)} (${e(s.near)}): ${e(s.text)}</span></li>`).join("")}</ul>` : ""}`;
}

function badgeStops(wx, parks) {
  document.querySelectorAll(".rbadge,.rnote").forEach(x => x.remove());
  STOPS.forEach(s => {
    const c = cards[s.n]; if (!c) return;
    const w = wx ? (wx.byStop[s.n] || []) : null;
    const codes = Object.entries(PARKS).filter(([, ns]) => ns.includes(s.n)).map(([code]) => code);
    const pk = codes.flatMap(code => parks ? (parks[code] || []) : []);
    const pkTop = pk.filter(a => a.level !== "info");
    const isPark = codes.length > 0;
    const items = [];
    if (w) w.forEach(a => items.push(`<li>${dot(a.level)}<span><b>${e(a.event)}</b>: ${e(a.headline)}</span></li>`));
    pkTop.forEach(a => items.push(`<li>${dot(a.level)}<span><b>${e(a.cat)}</b>: ${a.url ? `<a href="${e(a.url)}" target="_blank" rel="noopener">${e(a.title)}</a>` : e(a.title)}</span></li>`));
    const worst = items.length ? RP.worst([...(w || []).map(a => a.level), ...pkTop.map(a => a.level)]) : "green";
    const head = c.querySelector(".name");
    const b = document.createElement("span"); b.className = "rbadge"; b.style.background = COL[worst];
    b.textContent = items.length ? `${items.length} alert${items.length > 1 ? "s" : ""}` : "No alerts";
    head.after(b);
    const body = c.querySelector(".body"), n = document.createElement("div"); n.className = "rnote";
    n.innerHTML = `<div class="label">Road and weather alerts (checked ${tm(new Date())})</div>` +
      (items.length ? `<ul class="rlist">${items.join("")}</ul>` : `<p class="rsum">${dot("green")}No active weather alerts${isPark ? " or park closures" : ""} here right now.</p>`) +
      (pk.length > pkTop.length ? `<p class="rsum">${pk.length - pkTop.length} more park notice${pk.length - pkTop.length > 1 ? "s" : ""} on the <a href="https://www.nps.gov/${codes[0]}/planyourvisit/conditions.htm" target="_blank" rel="noopener">park's alerts page</a>.</p>` : "") +
      (wx ? "" : `<p class="rsum">${dot("gray")}Weather alerts could not be read.</p>`);
    body.prepend(n);
  });
}

async function check() {
  btn.disabled = true; btn.textContent = "Checking official sources…";
  panel.hidden = false; panel.innerHTML = `<p class="rsum">Reading the NPS, Caltrans, National Weather Service and park alert pages…</p>`;
  layer.clearLayers();
  const [a, b, c, d] = await Promise.allSettled([seki(), caltrans(), nws(), npsAlerts()]);
  const at = new Date();
  panel.innerHTML = `<div class="rtop"><h2>Road check at ${tm(at)}</h2><button class="btn small" id="rclose" aria-label="Hide road check">Hide</button></div>
    ${drawSeki(a.value, a.status === "rejected")}
    ${drawCaltrans(b.value, b.status === "rejected")}
    <h3>Weather and park alerts</h3>
    <p class="rsum">${c.status === "fulfilled" ? `${dot("green")}National Weather Service alerts are on each stop card${c.value.failed ? ` (${c.value.failed} stops did not answer)` : ""}.` : dot("gray") + "Could not read National Weather Service alerts."}
      ${d.status === "fulfilled" ? `${dot("green")}Park alerts for 7 national parks are on their stop cards.` : dot("gray") + `Could not read NPS park alerts${d.reason && /RATE/.test(d.reason.message) ? " (too many checks this hour; try later)" : ""}.`}</p>
    <h3>Official pages</h3><ul class="rlinks">${LINKS.map(([t, u]) => `<li><a href="${u}" target="_blank" rel="noopener">${e(t)}</a></li>`).join("")}</ul>
    <p class="rsum">Sequoia road hotline: ${HOTLINE} (press 1, then 1). Status can change within the hour; entrance stations have the latest chain rules.</p>`;
  badgeStops(c.status === "fulfilled" ? c.value : null, d.status === "fulfilled" ? d.value : null);
  document.getElementById("rclose").addEventListener("click", () => { panel.hidden = true; });
  const sb = document.getElementById("showseki");
  if (sb) sb.addEventListener("click", showSeki);
  btn.disabled = false; btn.textContent = "Check roads again";
}
function showSeki() {
  const all = Object.values(ROADGEO).flat();
  map.fitBounds(L.latLngBounds(all), {padding: [20, 20]});
  document.getElementById("map").scrollIntoView({behavior: "smooth", block: "nearest"});
}
btn.addEventListener("click", check);
}
