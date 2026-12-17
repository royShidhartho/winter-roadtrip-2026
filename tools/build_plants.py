"""Builds plants.js for plants.html from the research files in tools/plants_research/*.json.

Every photo is checked against the Wikimedia Commons API: files that are missing, not images,
or narrower than 800 px are dropped, and the license and author come from Commons itself.
Also fetches the coast-road route (US-101) from the OSRM public server for the map.
Run: python3 tools/build_plants.py
"""
import glob, html, json, os, re, urllib.parse, urllib.request

here = os.path.dirname(os.path.abspath(__file__))
UA = {"User-Agent": "roadtrip-plant-guide/1.0"}
REGIONS = [  # file prefix, short label, color
    ("r1", "High Plains", "#b5651d"),
    ("r2", "Grand Canyon", "#c2336b"),
    ("r3", "Mojave", "#d9840f"),
    ("r4", "Sequoia", "#8a5cd0"),
    ("r5", "Central coast", "#1c7fc4"),
    ("r6", "Redwood and Oregon coast", "#0c8f98"),
    ("r7", "Portland week", "#2f8a3c"),
]
TYPES = {"tree": "Trees", "shrub": "Shrubs", "cactus": "Cacti and succulents", "succulent": "Cacti and succulents",
         "grass": "Grasses", "fern": "Ferns, mosses, lichens", "moss/lichen": "Ferns, mosses, lichens",
         "wildflower": "Flowers", "vine": "Shrubs"}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return json.load(r)


def clean(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s or ""))).strip()


def commons(files):
    """File title -> {src, page, credit, license}, only for files that pass the checks."""
    out = {}
    files = sorted(set(files))
    for i in range(0, len(files), 40):
        q = urllib.parse.urlencode({"action": "query", "format": "json", "prop": "imageinfo", "iiurlwidth": 960,
                                    "iiprop": "url|extmetadata|size|mime", "titles": "|".join(files[i:i + 40])})
        d = get("https://commons.wikimedia.org/w/api.php?" + q)["query"]
        norm = {n["to"]: n["from"] for n in d.get("normalized", [])}
        for p in d["pages"].values():
            name = norm.get(p["title"], p["title"])
            ii = (p.get("imageinfo") or [None])[0]
            if "missing" in p or not ii:
                print("  photo missing:", name); continue
            if ii["mime"] not in ("image/jpeg", "image/png") or ii["width"] < 800:
                print("  photo rejected (type/size):", name, ii["mime"], ii["width"]); continue
            m = ii.get("extmetadata", {})
            src = ii.get("thumburl") or ii["url"]
            out[name] = {"src": src, "thumb": src.replace("/960px-", "/250px-"), "page": ii["descriptionurl"],
                         "credit": clean(m.get("Artist", {}).get("value"))[:80] or "Wikimedia Commons",
                         "license": clean(m.get("LicenseShortName", {}).get("value")) or "see Commons"}
    return out


regions, plants, seen = [], [], {}
for key, label, color in REGIONS:
    path = glob.glob(os.path.join(here, "plants_research", key + "_*.json"))
    if not path:
        print("no research file for", key); continue
    r = json.load(open(path[0]))
    regions.append({"key": key, "name": r["region"], "label": label, "color": color, "also": r.get("also_look_for", "")})
    for p in r["plants"]:
        files = ["File:" + re.sub(r"^(File|Image):", "", f["file"]).replace("_", " ") for f in p.get("photos", [])]
        sci = p["scientific"].strip()
        k = (key, sci.lower())  # the same species in another region keeps its own card, with that region's notes
        if k in seen:  # found twice in one region: one card, the extra place becomes a second pin
            seen[k]["also"].append({"where": p["where"], "lat": p["lat"], "lon": p["lon"], "region": key})
            continue
        src = p.get("source", "")
        if "api.inaturalist.org" in src:  # API links are JSON; send readers to the observation map instead
            src = "https://www.inaturalist.org/observations?" + urllib.parse.urlencode(
                {"taxon_name": sci.split(" (")[0], "lat": p["lat"], "lng": p["lon"], "radius": 15, "quality_grade": "research"})
        e = {"region": key, "common": p["common"], "sci": sci, "family": p.get("family", ""),
             "type": TYPES.get(p.get("type", "").lower(), "Shrubs"), "stop": p.get("stop", ""), "where": p["where"],
             "lat": round(float(p["lat"]), 4), "lon": round(float(p["lon"]), 4), "december": p["december"],
             "desc": p["desc"], "fact": p.get("fact", ""), "native": bool(p.get("native", True)),
             "source": src, "files": files, "also": []}
        seen[k] = e
        plants.append(e)

print("checking", sum(len(p["files"]) for p in plants), "photos on Commons")
ok = commons([f for p in plants for f in p["files"]])
for p in plants:
    p["photos"] = [ok[f] for f in p.pop("files") if f in ok]
    if not p["photos"]:
        print("  NO PHOTO, dropping:", p["common"])
plants = [p for p in plants if p["photos"]]

# Coast road for the map: Muir Woods north on US-101 to Portland
WAY = [(37.897, -122.581), (39.307, -123.799), (39.4457, -123.8053), (40.351, -123.926), (41.363, -124.023),
       (41.756, -124.201), (42.4071, -124.4210), (43.3665, -124.2179), (43.7022, -124.0960), (43.983, -124.100),
       (44.3112, -124.1040), (44.6368, -124.0535), (44.9582, -124.0179), (45.4562, -123.8440), (45.892, -123.961),
       (45.5152, -122.6784)]
r = get("https://router.project-osrm.org/route/v1/driving/" + ";".join(f"{lo},{la}" for la, lo in WAY)
        + "?overview=simplified&geometries=geojson")["routes"][0]
coast = {"mi": round(r["distance"] / 1609.34), "min": round(r["duration"] / 60),
         "line": [[round(la, 4), round(lo, 4)] for lo, la in r["geometry"]["coordinates"]]}

open(os.path.join(here, "..", "plants.js"), "w").write(
    "// Generated by tools/build_plants.py from tools/plants_research/*.json; photos checked on Wikimedia Commons.\n"
    "window.REGIONS = " + json.dumps(regions, ensure_ascii=False) + ";\n"
    "window.PLANTS = " + json.dumps(plants, ensure_ascii=False, separators=(",", ":")) + ";\n"
    "window.COAST = " + json.dumps(coast, separators=(",", ":")) + ";\n")
print(len(plants), "plants in", len(regions), "regions; coast road", coast["mi"], "mi")
