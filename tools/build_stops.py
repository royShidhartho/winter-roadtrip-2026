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

stop("Lubbock, TX", "2026-12-20", 33.5779, -101.8552, "start", 54, 27, "Sunny, dry, windy",
     w("denim", "cream", "rust"), "A long car day: comfortable layers. Rust and denim suit the plains light at sunrise.",
     ["About 7 to 8 hours to Holbrook. Petrified Forest waits for tomorrow morning, so no rush to beat the park gates.", "Time zone changes to Mountain time in New Mexico (gain 1 hour)."],
     ph("Lubbock Skyline.jpg", "Lubbock April 2022 05"))
stop("Holbrook, AZ", "2026-12-20", 34.9022, -110.1582, "stay", 52, 18, "Cold, dry, clear nights",
     w("denim", "mustard", "cream"), "A rest stop on Route 66: comfortable layers.",
     ["Petrified Forest is close: the south entrance (Rainbow Forest) is about 20 minutes away on US-180.", "Nights drop well below freezing at 1,550 m (5,100 ft). Fill the tank here; services inside the park are few."],
     ph("Wigwam Motel, Holbrook, AZ 2023-10-05.jpg", "Dinosaurs of Holbrook, AZ.jpg"), sleep="Airbnb, Dec 20 to 21")
stop("Petrified Forest National Park", "2026-12-21", 35.0655, -109.7815, "park", 47, 21, "Sunny, cold wind",
     w("teal", "cobalt", "white", "mustard"), "The Painted Desert is red, pink, and lavender. Teal, blue, and white stand out; red and brown blend in.",
     ["Park road gates close in late afternoon; last entry is earlier. Check hours on the day.", "From Holbrook, enter at the south end (US-180) and drive the 28-mile park road north; it ends at I-40, which goes west to Flagstaff."],
     ph("Blue Mesa Painted Desert.jpg", "Fossilized wood at Petrified Forest.jpg", "The PEFO Tepees.jpg"))
stop("Flagstaff, AZ", "2026-12-21", 35.1983, -111.6513, "stay", 43, 17, "Cold; snow on the ground is common",
     w("red", "mustard", "cream", "forest"), "Snow and dark pines: warm red and mustard look best. Skip white outerwear in snow.",
     ["Elevation 2,100 m (7,000 ft): nights well below freezing. Pack real winter coats, gloves, and hats.", "Roads can be icy in the morning, and Dec 22 starts before sunrise to reach Antelope Canyon by 9 AM."],
     ph("Flagstaff, United States (Unsplash).jpg", "Route 66 in Flagstaff"), sleep="Airbnb, Dec 21 to 22")
stop("Antelope Canyon", "2026-12-22", 36.8619, -111.3743, "sight", 46, 27, "Cold outside; the slot is shaded and still",
     w("white", "cobalt", "black"), "The canyon walls glow orange and red: white, cobalt, or black stand out. Avoid orange and red.",
     ["Tour slot at 9 AM. Use the check-in address on the booking (Upper and Lower canyons check in at different places) and arrive 30 minutes early.", "Flagstaff to Antelope Canyon is about 2 h 30 min on US-89 with no stops: leave by 6 AM, before sunrise, and allow for ice.", "Arizona time: Page and the Navajo Nation are on the same clock in December.", "Bags are usually not allowed in the canyon; phones are fine."],
     ph("Upper Antelope Canyon 03 2013.jpg", "Lower Antelope Canyon November 2018 006.jpg"), q="Antelope Canyon, Page, AZ")
stop("Grand Canyon National Park (South Rim)", "2026-12-22", 36.0579, -112.1431, "park", 43, 18, "Cold, clear; ice on rim paths",
     w("cobalt", "teal", "yellow", "white"), "The canyon is layered orange and red with a haze of blue. Cobalt, teal, and yellow separate you from the rock.",
     ["Rim paths can be icy; wear shoes with grip.", "Leave south on AZ-64 to Williams, then I-40 and US-93 to Las Vegas. Sunset is about 5:15 PM, so most of that drive is in the dark.", "From Page, US-89 to Cameron, then AZ-64 in at the east (Desert View) entrance: Desert View Drive has the overlooks on the way to Grand Canyon Village."],
     ph("Dawn on the S rim", "Grand Canyon Powell Point", "Grand Canyon - Hopi Point"))
stop("Las Vegas, NV", "2026-12-22", 36.1147, -115.1728, "stay", 57, 38, "Mild days, cold nights",
     w("black", "red", "gold", "silver"), "Neon at night: black with one bright or metallic piece looks sharp on the Strip.",
     ["Staying in North Las Vegas, about 20 minutes from the Strip. Expect to arrive late in the evening.", "Time zone changes to Pacific time in Nevada (gain 1 hour).", "Evenings drop to about 3 °C; bring a jacket for walking the Strip."],
     ph("Welcome to Las Vegas sign.jpg", "The Bellagio Fountains", "Vegas Strip viewed from the STRAT.jpg"), sleep="Airbnb in North Las Vegas, Dec 22 to 23")
stop("Red Rock Canyon National Conservation Area", "2026-12-23", 36.1357, -115.4279, "park", 52, 34, "Cool, sunny",
     w("white", "cobalt", "teal", "denim"), "Bright red and cream sandstone: blue, teal, and white stand out. Avoid red and rust.",
     ["The 13-mile Scenic Drive needs a timed-entry reservation (Recreation.gov) from October to May, 8 AM to 5 PM.", "30 minutes west of the Strip. Allow 2 hours."],
     ph("Red Rock Canyon National Conservation Area view", "A hiker at Red Rock Canyon.jpg", "High Point Overlook.jpg"))
stop("Death Valley National Park", "2026-12-23", 36.4570, -116.8660, "park", 65, 39, "Mild, sunny; the best season to visit",
     w("red", "cobalt", "pink", "black"), "Salt flats are white and dunes are tan: strong saturated colors and black look dramatic. Avoid beige.",
     ["Zabriskie Point and Badwater Basin are close together; the dunes are 30 minutes north.", "Fill the tank in Pahrump. The drive on to Bakersfield is mostly in the dark."],
     ph("Mesquite Sand Dunes", "LakeBadwater crop.jpg", "TelescopePeak031411.jpg"))
stop("Bakersfield, CA", "2026-12-23", 35.3733, -119.0187, "stay", 57, 39, "Cool; dense morning fog is common",
     w("mustard", "denim", "cream"), "A rest stop: comfortable layers.",
     ["Two nights here: Joshua Tree is a day trip on Dec 24. Tule fog can cut visibility to near zero in the morning; drive slowly."],
     ph("2008-0621-Bakersfield-pan", "2009-0726-CA-Bakersfield-FoxTheater.jpg"), sleep="Airbnb, Dec 23 to 25")
stop("Joshua Tree National Park", "2026-12-24", 34.0128, -116.1680, "park", 59, 34, "Mild, sunny days; cold after sunset",
     w("cobalt", "red", "white", "teal"), "Tan boulders and gray-green Joshua trees: cobalt, red, and white stand out against the rock.",
     ["Day trip from Bakersfield and back: a long day in the car (see the day total). Leave early; sunset is about 4:40 PM.", "Enter at the west entrance (town of Joshua Tree). Hidden Valley, Barker Dam, and Keys View are close to it.", "Christmas Eve: the park is open; visitor centers may close early. No food or fuel inside the park."],
     ph("Joshua Tree National Park 2013.jpg", "Giant Marbles in Joshua Tree", "Joschua Tree National Park Rock formation"), q="Joshua Tree National Park West Entrance")
stop("Sequoia National Park", "2026-12-25", 36.5647, -118.7727, "park", 40, 24, "Cold; snow on the ground in the Giant Forest",
     w("red", "yellow", "cobalt", "pink"), "Cinnamon-red trunks, dark green, and snow: red, yellow, and bright blue stand out. Skip white, brown, and green.",
     ["Tire chains must be carried in winter and may be required even on 4-wheel drive. Rent them in Three Rivers. Check the road line: 559-565-3341.", "The last hour up to the General Sherman Tree is steep and winding.", "Christmas Day: visitor centers and the Giant Forest Museum may be closed. Pack food.", "Leave by about 2 PM: Sequoia to Pacifica is about 4½ hours, mostly after dark."],
     ph("Red Fir by Crescent Meadow.jpg", "Tharp's log.jpg", "Kaweah downValley.jpg"))
stop("Pacifica, CA", "2026-12-25", 37.6138, -122.4869, "stay", 57, 45, "Cool, damp, windy by the water",
     w("mustard", "navy", "cream"), "Gray coast: a mustard or cream layer brightens photos.",
     ["20 minutes south of San Francisco. Expect to arrive late on Christmas night."],
     ph("Pacifica, California - aerial view.jpg", "Pacifica, California sky and sea.jpg"), sleep="Airbnb, Dec 25 to 26")
stop("San Francisco, CA", "2026-12-26", 37.8078, -122.4750, "sight", 57, 46, "Cool; fog or showers possible",
     w("navy", "white", "mustard", "emerald"), "The Golden Gate Bridge is orange-red: navy, white, and green contrast with it. Skip red and orange.",
     ["Pin is at the Golden Gate Bridge viewpoints. Layers and a windproof jacket.", "Bridge toll is charged southbound only, by license plate."],
     ph("GoldenGateBridge BakerBeach MC.jpg", "FerryBuildingEmbarcaderoBayBridge.JPG", "Bay Bridge 2022.jpg"), q="Golden Gate Bridge Welcome Center, San Francisco")
stop("Muir Woods National Monument", "2026-12-26", 37.8970, -122.5811, "park", 55, 41, "Cool, damp, dim under the trees",
     w("red", "yellow", "white", "pink"), "A dark green and brown forest with low light: red, yellow, and white keep you visible in photos.",
     ["Parking or shuttle reservation is required in advance (gomuirwoods.com). No cell signal at the park.", "Muir Woods to San Jose is about 1 h 30 min; leave before the evening traffic."],
     ph("Muir Woods National Monument (47879029461).jpg", "Muir Woods Entry Sign"))
stop("San Jose, CA", "2026-12-26", 37.3382, -121.8863, "stay", 59, 42, "Mild; showers possible",
     w("navy", "mustard", "cream"), "A city night: easy layers.",
     ["Pin is downtown San Jose; tap Google Maps for the Airbnb.", "From here the trip takes the coast road (CA-1 and US-101) to Portland: about two days of driving, with Crescent City near the halfway point."],
     ph("San Jose California Skyline.jpg", "California downtown San Jose street scene.JPG"), sleep="Airbnb, Dec 26 to 27")
stop("Portland, OR", "2026-12-27", 45.5152, -122.6784, "stay", 46, 36, "Rain most days; snow or ice is possible",
     w("mustard", "red", "teal", "forest"), "Gray skies and evergreen: mustard and red rain jackets look great. Waterproof shoes matter more than color.",
     ["Base until Jan 2. Leaving San Jose on Dec 27 with a night on the coast puts arrival on Dec 28.", "Day-trip ideas: Columbia River Gorge and Multnomah Falls (40 min), Cannon Beach (1 h 30 min), Mt. Hood (1 h 30 min; carry chains).", "Winter storms can close stretches of US-101 with slides or flooding; check Caltrans QuickMap and Oregon TripCheck before the drive north."],
     ph("Pearl District and Broadway Bridge.jpg", "HawthorneBridge-Pano.jpg", "Haystack Rock, Oregon (drone photograph).jpg", "Multnomah Falls Lodge"), sleep="Portland area, until Jan 2")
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
