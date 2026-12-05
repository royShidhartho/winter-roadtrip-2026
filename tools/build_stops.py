"""Builds stops.js from the stop table below and tools/photo_candidates.json (Wikimedia Commons metadata)."""
import json, os, urllib.parse
here = os.path.dirname(__file__)
cands = {c["f"]: c for v in json.load(open(os.path.join(here, "photo_candidates.json"))).values() for c in v}
def ph(*names):
    out = []
    for n in names:
        c = next((cands[k] for k in cands if k.startswith(n)), None)
        if c: out.append({"src": c["thumb"], "page": c["page"], "credit": (c["artist"] or "Wikimedia Commons"), "license": c["lic"]})
        else: print("MISSING PHOTO", n)
    return out
S = []
def stop(name, day, lat, lon, kind, hi, lo, sky, wear, why, notes, photos, q=None, sleep=None):
    S.append(dict(name=name, day=day, lat=lat, lon=lon, kind=kind, hi=hi, lo=lo, sky=sky, wear=wear, why=why, notes=notes,
                  photos=photos, sleep=sleep, maps="https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(q or name)))
C = dict(mustard=["Mustard", "#d9a520"], white=["White", "#f5f3ec"], cream=["Cream", "#efe3c8"], teal=["Teal", "#12808a"], cobalt=["Cobalt blue", "#1f4fb5"],
         red=["Red", "#c8232c"], rust=["Rust", "#b3532a"], emerald=["Emerald", "#0f8a5f"], sky=["Sky blue", "#6fb7e6"], black=["Black", "#1c1c1c"],
         coral=["Coral", "#f0705a"], pink=["Hot pink", "#e2408f"], purple=["Purple", "#6c3fa8"], orange=["Orange", "#ee7a1c"], yellow=["Yellow", "#f4cf2b"],
         navy=["Navy", "#1d2f55"], denim=["Denim", "#4a6f9c"], burgundy=["Burgundy", "#7d1f35"], lav=["Lavender", "#b59be0"], turq=["Turquoise", "#22b3b0"],
         gold=["Gold", "#c9a227"], forest=["Forest green", "#2d5f3f"], silver=["Silver", "#c4c8cc"])
w = lambda *k: [C[x] for x in k]

stop("Lubbock, TX", "2026-12-21", 33.5779, -101.8552, "start", 54, 27, "Sunny, dry, windy",
     w("denim", "cream", "rust"), "A long car day: comfortable layers. Rust and denim suit the plains light at sunrise.",
     ["Leave before sunrise: about 6.5 hours to Petrified Forest, which closes around 5 PM.", "Time zone changes to Mountain time in New Mexico (gain 1 hour)."],
     ph("Lubbock Skyline.jpg", "Lubbock April 2022 05"))
stop("Petrified Forest National Park", "2026-12-21", 35.0655, -109.7815, "park", 47, 21, "Sunny, cold wind",
     w("teal", "cobalt", "white", "mustard"), "The Painted Desert is red, pink, and lavender. Teal, blue, and white stand out; red and brown blend in.",
     ["Park road gates close in late afternoon; last entry is earlier. Check hours on the day.", "28-mile park road runs north to south; exit at the south end onto US-180 toward Holbrook, then I-40 to Flagstaff (about 1 h 45 min)."],
     ph("Blue Mesa Painted Desert.jpg", "Fossilized wood at Petrified Forest.jpg", "The PEFO Tepees.jpg"))
stop("Flagstaff, AZ", "2026-12-21", 35.1983, -111.6513, "stay", 43, 17, "Cold; snow on the ground is common",
     w("red", "mustard", "cream", "forest"), "Snow and dark pines: warm red and mustard look best. Skip white outerwear in snow.",
     ["Elevation 2,100 m (7,000 ft): nights well below freezing. Pack real winter coats, gloves, and hats.", "Roads can be icy in the morning."],
     ph("Flagstaff, United States (Unsplash).jpg", "Route 66 in Flagstaff"), sleep="Airbnb, Dec 21 to 22")
stop("Grand Canyon National Park (South Rim)", "2026-12-22", 36.0579, -112.1431, "park", 43, 18, "Cold, clear; ice on rim paths",
     w("cobalt", "teal", "yellow", "white"), "The canyon is layered orange and red with a haze of blue. Cobalt, teal, and yellow separate you from the rock.",
     ["About 1 h 30 min from Flagstaff. Rim paths can be icy; wear shoes with grip.", "Leave east on Desert View Drive (AZ-64) toward Cameron to reach Page without backtracking."],
     ph("Dawn on the S rim", "Grand Canyon Powell Point", "Grand Canyon - Hopi Point"))
stop("Horseshoe Bend", "2026-12-22", 36.8791, -111.5104, "sight", 46, 27, "Cool, sunny, breezy at the rim",
     w("white", "yellow", "turq", "coral"), "Orange cliffs around a green river. White and yellow pop on the rim; turquoise echoes the water.",
     ["City of Page parking fee (about $10 per car). 1.5-mile round-trip walk.", "About 2 h 30 min from the Grand Canyon by Desert View and US-89."],
     ph("Grand Canyon Horseshoe Bend.jpg", "Horse Shoe Bend Hike.jpg"))
stop("Page, AZ (1501 Coppermine Rd)", "2026-12-22", 36.9000, -111.4580, "sight", 46, 27, "Cool, sunny",
     w("white", "turq", "mustard"), "Sandstone and desert sky: light, bright colors read well.",
     ["Pin is approximate: I could not confirm what is at 1501 Coppermine Rd. Tap the Google Maps button for the exact spot.", "Good place for fuel and food before the long drive west."],
     ph("Page, Arizona.JPG", "Glen Canyon Dam MC.jpg"), q="1501 Coppermine Rd, Page, AZ 86040")
stop("The Wave (Coyote Buttes North)", "2026-12-22", 36.9959, -112.0062, "sight", 44, 22, "Cold, sunny; no shade or water",
     w("white", "cobalt", "turq", "black"), "The rock is striped red, orange, and cream. Solid white, blue, or black gives the cleanest photos.",
     ["PERMIT REQUIRED and checked by rangers. Advance lottery is 4 months ahead; the daily lottery is entered 2 days before from the Page/Kanab area on the Recreation.gov app. Without a permit already in hand, this stop cannot happen on Dec 22.", "6.4-mile round-trip hike with no marked trail, 3 to 4 hours, from Wire Pass on an unpaved road.", "Alternative with no permit: Toadstool Hoodoos, right on US-89 between Page and Kanab (1.8-mile round trip)."],
     ph("TheWave 1600pixels.jpg", "Wave Panorama.jpg", "Landscape-Arizona-Wave"), q="The Wave Trail, Kanab, UT 84741")
stop("Lake Mead National Recreation Area", "2026-12-22", 36.0106, -114.7960, "park", 57, 38, "Mild, sunny",
     w("white", "coral", "yellow"), "Deep blue water against pale desert hills: white and warm brights contrast both.",
     ["About 4 h 30 min from Page. You will likely arrive after sunset (about 4:30 PM); consider moving this to the morning of Dec 23.", "Time zone changes to Pacific time in Nevada (gain 1 hour)."],
     ph("Lake Mead 1.jpg", "LakeMead-redstone.jpg"))
stop("Las Vegas, NV", "2026-12-22", 36.1147, -115.1728, "stay", 57, 38, "Mild days, cold nights",
     w("black", "red", "gold", "silver"), "Neon at night: black with one bright or metallic piece looks sharp on the Strip.",
     ["Staying in North Las Vegas, about 20 minutes from the Strip.", "Evenings drop to about 3 °C; bring a jacket for walking the Strip."],
     ph("Welcome to Las Vegas sign.jpg", "The Bellagio Fountains", "Vegas Strip viewed from the STRAT.jpg"), sleep="Airbnb in North Las Vegas, Dec 22 to 23")
stop("Red Rock Canyon National Conservation Area", "2026-12-23", 36.1357, -115.4279, "park", 52, 34, "Cool, sunny",
     w("white", "cobalt", "teal", "denim"), "Bright red and cream sandstone: blue, teal, and white stand out. Avoid red and rust.",
     ["The 13-mile Scenic Drive needs a timed-entry reservation (Recreation.gov) from October to May, 8 AM to 5 PM.", "30 minutes west of the Strip. Allow 2 hours."],
     ph("Red Rock Canyon National Conservation Area view", "A hiker at Red Rock Canyon.jpg", "High Point Overlook.jpg"))
stop("Death Valley National Park", "2026-12-23", 36.4570, -116.8660, "park", 65, 39, "Mild, sunny; the best season to visit",
     w("red", "cobalt", "pink", "black"), "Salt flats are white and dunes are tan: strong saturated colors and black look dramatic. Avoid beige.",
     ["About 2 hours from Red Rock to Furnace Creek. Zabriskie Point and Badwater Basin are close together; the dunes are 30 minutes north.", "Fill the tank in Pahrump. About 4 h 30 min on to Bakersfield, mostly in the dark."],
     ph("Mesquite Sand Dunes", "LakeBadwater crop.jpg", "TelescopePeak031411.jpg"))
stop("Bakersfield, CA", "2026-12-23", 35.3733, -119.0187, "stay", 57, 39, "Cool; dense morning fog is common",
     w("mustard", "denim", "cream"), "A rest stop: comfortable layers.",
     ["Two nights here. Tule fog can cut visibility to near zero in the morning; drive slowly."],
     ph("2008-0621-Bakersfield-pan", "2009-0726-CA-Bakersfield-FoxTheater.jpg"), sleep="Airbnb, Dec 23 to 25")
stop("Sequoia National Park", "2026-12-24", 36.5647, -118.7727, "park", 40, 24, "Cold; snow on the ground in the Giant Forest",
     w("red", "yellow", "cobalt", "pink"), "Cinnamon-red trunks, dark green, and snow: red, yellow, and bright blue stand out. Skip white, brown, and green.",
     ["Tire chains must be carried in winter and may be required even on 4-wheel drive. Rent them in Three Rivers. Check the road line: 559-565-3341.", "About 2 h 30 min from Bakersfield to the General Sherman Tree. The last hour is steep and winding.", "Christmas Eve: visitor center hours are short."],
     ph("Red Fir by Crescent Meadow.jpg", "Tharp's log.jpg", "Kaweah downValley.jpg"))
stop("Big Sur, CA", "2026-12-25", 36.3715, -121.9018, "sight", 60, 43, "Cool; rain and wind are possible",
     w("red", "mustard", "white", "orange"), "Blue-gray ocean and green cliffs: red, mustard, and orange stand out even under cloud.",
     ["About 4 hours from Bakersfield to Bixby Bridge by Paso Robles and Monterey.", "Highway 1 often has storm closures south of Big Sur; check Caltrans QuickMap that morning. Bixby Bridge is reachable from the north (Carmel).", "Christmas Day: most restaurants and shops are closed. Pack food."],
     ph("Bixby Bridge por Gustavo Gerdel.jpg", "McWay Falls", "Central Californian Coastline"), q="Bixby Creek Bridge, Big Sur, CA")
stop("Natural Bridges State Beach", "2026-12-25", 36.9503, -122.0575, "sight", 60, 41, "Cool, breezy",
     w("orange", "yellow", "coral", "white"), "Monarch butterflies winter here and the sunsets are gold: orange, yellow, and coral match the scene.",
     ["Monarch butterflies cluster in the eucalyptus grove from mid-October through January.", "Sunset about 4:55 PM, a good time for the rock arch. 1 h 15 min on to Pacifica."],
     ph("2025-08-11 15 22 42", "2025-08-11 16 34 37"), q="Natural Bridges State Beach, Santa Cruz, CA")
stop("Pacifica, CA", "2026-12-25", 37.6138, -122.4869, "stay", 57, 45, "Cool, damp, windy by the water",
     w("mustard", "navy", "cream"), "Gray coast: a mustard or cream layer brightens photos.",
     ["20 minutes south of San Francisco."],
     ph("Pacifica, California - aerial view.jpg", "Pacifica, California sky and sea.jpg"), sleep="Airbnb, Dec 25 to 26")
stop("San Francisco, CA", "2026-12-26", 37.8078, -122.4750, "sight", 57, 46, "Cool; fog or showers possible",
     w("navy", "white", "mustard", "emerald"), "The Golden Gate Bridge is orange-red: navy, white, and green contrast with it. Skip red and orange.",
     ["Pin is at the Golden Gate Bridge viewpoints. Layers and a windproof jacket.", "Bridge toll is charged southbound only, by license plate."],
     ph("GoldenGateBridge BakerBeach MC.jpg", "FerryBuildingEmbarcaderoBayBridge.JPG", "Bay Bridge 2022.jpg"), q="Golden Gate Bridge Welcome Center, San Francisco")
stop("Muir Woods National Monument", "2026-12-26", 37.8970, -122.5811, "park", 55, 41, "Cool, damp, dim under the trees",
     w("red", "yellow", "white", "pink"), "A dark green and brown forest with low light: red, yellow, and white keep you visible in photos.",
     ["Parking or shuttle reservation is required in advance (gomuirwoods.com). No cell signal at the park.", "It is about 10 hours of driving from here to Portland. Leaving by late morning means arriving near midnight; consider splitting the drive."],
     ph("Muir Woods National Monument (47879029461).jpg", "Muir Woods Entry Sign"))
stop("Portland, OR", "2026-12-26", 45.5152, -122.6784, "stay", 46, 36, "Rain most days; snow or ice is possible",
     w("mustard", "red", "teal", "forest"), "Gray skies and evergreen: mustard and red rain jackets look great. Waterproof shoes matter more than color.",
     ["Base for the week, Dec 26 to Jan 2.", "Day-trip ideas: Columbia River Gorge and Multnomah Falls (40 min), Cannon Beach (1 h 30 min), Mt. Hood (1 h 30 min; carry chains).", "I-5 over Siskiyou Summit (Oregon border) can require chains in storms; check TripCheck before the drive north."],
     ph("Pearl District and Broadway Bridge.jpg", "HawthorneBridge-Pano.jpg", "Haystack Rock, Oregon (drone photograph).jpg", "Multnomah Falls Lodge"), sleep="Portland area, Dec 26 to Jan 2")
stop("Portland International Airport (PDX)", "2027-01-02", 45.5898, -122.5951, "end", 46, 36, "Rain likely",
     w("navy", "cream"), "Travel day: comfortable layers.",
     ["Fly out Jan 2. Return the rental car and allow extra time for holiday crowds."],
     [], q="Portland International Airport")
# Highs and rain/snow odds: Open-Meteo archive, 2016-2025, visit date +/- 3 days (tools/climate.json).
# Lows stay as the station normals typed above: the archive grid runs warm at night in valleys and on plateaus.
clim = json.load(open(os.path.join(here, "climate.json")))
toC = lambda f: round((f - 32) * 5 / 9)
for i, s in enumerate(S):
    c = clim[s["name"]]; s["n"] = i + 1
    s["hi"], s["lo"], s["precip"], s["snow"] = toC(c["hi"]), toC(s["lo"]), c["precip"], c["snow"]
open(os.path.join(here, "..", "stops.js"), "w").write("// Generated by tools/build_stops.py. Edit that file, then rerun it.\nwindow.STOPS = " + json.dumps(S, indent=1, ensure_ascii=False) + ";\n")
print(len(S), "stops;", sum(len(s["photos"]) for s in S), "photos")
