"""Builds spots.js: optional top spots shown with the map's "Top spots" toggle.
Each row: day, verdict (pick = Sid's own pick, top = top pick, maybe = if time), name, lat, lon, time needed, note, optional parking link.
Coordinates checked against OpenStreetMap (Nominatim) on 2026-12-19. Edit here, then rerun."""
import json, os, urllib.parse
here = os.path.dirname(__file__)
R = [
# Dec 20 to Red Rock: Sid's own picks and parking links from the "Pick your trip spots" page (2026-12-19).
 ("2026-12-20", "pick", "Blue Hole, Santa Rosa", 34.940447, -104.673239, "15 min · 5 min off I-40", "Bright blue spring-fed pool right off the highway.", "https://maps.app.goo.gl/uaDen6pkZZftYkm17"),
 ("2026-12-21", "pick", "Painted Desert Inn + Kachina Point", 35.0845158, -109.7881035, "30 min · north end", "Red-and-pink Painted Desert views; the north visitor center.", "https://maps.app.goo.gl/TceHhqsQABQJLC7i6"),
 ("2026-12-21", "pick", "Blue Mesa loop", 34.939453, -109.7562697, "1 h · park road", "1-mile trail down into blue-and-purple badlands.", "https://maps.app.goo.gl/LiSPm3a6JE3nTdzs7"),
 ("2026-12-21", "pick", "Agate Bridge", 34.892627, -109.794007, "15 min · park road", "A petrified log bridging a gully.", "https://maps.app.goo.gl/YsefzPV1RVuKnJkSA"),
 ("2026-12-21", "pick", "Crystal Forest", 34.8637689, -109.7918444, "30 min · park road", "Glittering quartz logs on a flat loop.", "https://maps.app.goo.gl/Sm7zw6DqDLCdviqu9"),
 ("2026-12-21", "pick", "Newspaper Rock", 34.9619617, -109.7988885, "20 min · park road", "Hundreds of petroglyphs.", "https://maps.app.goo.gl/8FPVufJUAPg46Q659"),
 ("2026-12-21", "pick", "Giant Logs", 34.8154923, -109.8669432, "45 min · south entrance", "The biggest petrified logs, on a 0.4-mile loop behind the museum.", "https://maps.app.goo.gl/WF2BbDP4aw7WQye67"),
 ("2026-12-21", "pick", "Meteor Crater", 35.0277544, -111.0221934, "1¼ h · 6 mi off I-40", "Crater nearly a mile across. Last entry before 5 PM.", "https://maps.app.goo.gl/Ug4t1oK2D7Gj2pDh7"),
 ("2026-12-22", "pick", "Horseshoe Bend", 36.8791, -111.5104, "1 h · 10 min from Antelope", "1.5-mile round-trip walk to the river bend. Paid parking.", ""),
 ("2026-12-22", "pick", "Mather Point (sunset)", 36.0617153, -112.1077222, "45 min · Grand Canyon Village", "Sunset spot with easy parking.", "https://maps.app.goo.gl/HFdSJmrQ7yP25fRC7"),
 ("2026-12-22", "pick", "Hopi Point", 36.0743964, -112.1549687, "45 min · Hermit Road", "Open to cars in December for vehicles under 22 ft, when there's no snow.", "https://maps.app.goo.gl/AnkHDSzwStL5uBtj6"),
 ("2026-12-22", "pick", "Desert View Watchtower", 36.0440058, -111.8253721, "30 min · east entrance", "1930s stone tower with the first big view of the canyon.", "https://maps.app.goo.gl/N8MSaRskhg558EM26"),
 ("2026-12-22", "pick", "Navajo Point", 36.0381014, -111.8378028, "15 min · Desert View Drive", "Wide river views just west of the Watchtower.", "https://maps.app.goo.gl/BGYNfidYaVTwnP7H7"),
 ("2026-12-23", "pick", "Red Rock Canyon Overlook", 36.1171083, -115.4447558, "15 min · on NV-159", "Main overlook of the escarpment.", "https://maps.app.goo.gl/p3jHJMhLNw5UBwMs7"),
 ("2026-12-23", "pick", "Calico 1", 36.1462998, -115.4312022, "30 min · Scenic Drive", "Red sandstone beside the first pull-out. Timed entry needed.", "https://maps.app.goo.gl/5aA4cvEczQzqpZ8u8"),
 ("2026-12-23", "top",   "Zabriskie Point", 36.4204, -116.8102, "30 min · Hwy 190", "The signature gold badlands view, a short walk up from the lot."),
 ("2026-12-23", "top",   "Badwater Basin", 36.2300, -116.7670, "1¼ h round trip · 17 mi south", "Lowest point in North America. Reopened Dec 9 after the floods."),
 ("2026-12-23", "maybe", "Devil's Golf Course", 36.2858, -116.8262, "20 min · off Badwater Rd", "Jagged salt crystals. Its side road may still be closed."),
 ("2026-12-23", "top",   "Furnace Creek", 36.4617, -116.8656, "45 min · Hwy 190", "Lunch, fuel and restrooms before the long drive to Bakersfield."),
 ("2026-12-23", "top",   "Mesquite Flat Sand Dunes", 36.6064, -117.1155, "45 min · Hwy 190, sunset", "Walk out a few hundred yards. Best light in the last hour."),
 ("2026-12-24", "top",   "Hidden Valley Nature Trail", 34.0124, -116.1680, "1 h · 15 min from west entrance", "1-mile loop through a ring of boulders. The park's best short walk."),
 ("2026-12-24", "top",   "Barker Dam petroglyphs", 34.0251, -116.1422, "45 min · near Hidden Valley", "Trail partly closed for work; the petroglyphs are still reachable."),
 ("2026-12-24", "top",   "Keys View", 33.9268, -116.1876, "40 min · 20 min detour", "Ridge view over the Coachella Valley to the San Andreas Fault."),
 ("2026-12-24", "maybe", "Skull Rock", 33.9977, -116.0597, "15 min · 20 min farther east", "Roadside skull-shaped boulder. Trail partly closed; visible from the road."),
 ("2026-12-25", "top",   "Tunnel Rock", 36.5021, -118.8123, "5 min · Generals Hwy", "A road once ran under this boulder, just past the entrance."),
 ("2026-12-25", "top",   "Big Trees Trail + Giant Forest Museum", 36.5647, -118.7735, "1 h · Giant Forest", "Flat 0.7-mile boardwalk around a meadow ringed by sequoias. Museum may be closed on Christmas."),
 ("2026-12-25", "top",   "General Sherman Tree", 36.5816, -118.7514, "1 h · Giant Forest", "Largest tree on Earth. Paved 0.5-mile trail, steep coming back up."),
 ("2026-12-26", "top",   "Golden Gate Bridge Vista Point", 37.8324, -122.4795, "20 min · north end of the bridge", "The easy lot for a big van. Battery Spencer's lot is tiny."),
 ("2026-12-26", "top",   "Lands End + Sutro Baths", 37.7804, -122.5137, "1 h · NW San Francisco", "Cliff trail with bridge views and the old baths' ruins."),
 ("2026-12-26", "maybe", "Painted Ladies, Alamo Square", 37.7762, -122.4328, "20 min", "The row of Victorian houses. Street parking is hard with a van."),
 ("2026-12-26", "maybe", "Lombard Street", 37.8021, -122.4187, "20 min", "The crooked street. Walk it rather than drive the van."),
 ("2026-12-26", "top",   "Fisherman's Wharf + Pier 39", 37.8087, -122.4098, "1½ h · dinner", "Sea lions and dinner, then about 1 hour to San Jose."),
 ("2026-12-27", "top",   "Avenue of the Giants (Founders Grove)", 40.3517, -123.9246, "45 min · beside US-101", "31-mile redwood drive; Founders Grove is a flat 0.5-mile loop."),
 ("2026-12-27", "maybe", "Lady Bird Johnson Grove", 41.3030, -124.0200, "45 min · near Orick", "1.5-mile loop in old-growth redwoods. Skip after 3:30 PM."),
 ("2026-12-27", "top",   "Samuel H. Boardman corridor", 42.1910, -124.3660, "45 min · day 2, Oregon", "Sea arches and stacks at pull-outs north of Brookings."),
 ("2026-12-27", "top",   "Cannon Beach, Haystack Rock", 45.8844, -123.9686, "45 min · day 2, last stop", "The big sea stack, about 1½ hours before Portland."),
]
S = [dict(day=d, tag=t, name=n, lat=a, lon=o, time=tm, note=nt, link=(rest[0] if rest else ""),
          maps="https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(f"{a},{o}")) for d, t, n, a, o, tm, nt, *rest in R]
open(os.path.join(here, "..", "spots.js"), "w").write("// Generated by tools/build_spots.py. Edit that file, then rerun it.\nwindow.SPOTS = " + json.dumps(S, indent=1, ensure_ascii=False) + ";\n")
print(len(S), "spots")
