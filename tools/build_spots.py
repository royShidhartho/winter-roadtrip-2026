"""Builds spots.js: optional top spots shown with the map's "Top spots" toggle.
Each row: day, verdict (top = top pick, maybe = if time), name, lat, lon, time needed, note.
Coordinates checked against OpenStreetMap (Nominatim) on 2026-12-19. Edit here, then rerun."""
import json, os, urllib.parse
here = os.path.dirname(__file__)
R = [
 ("2026-12-20", "top",   "Blue Hole, Santa Rosa", 34.9406, -104.6728, "15 min · 5 min off I-40", "Bright blue spring-fed pool right off the highway. A good leg-stretch about 3½ hours in."),
 ("2026-12-20", "maybe", "Albuquerque Old Town", 35.0961, -106.6697, "1 h · 15 min off I-40", "Plaza, adobe church and New Mexican food. Eat in Gallup instead if running late."),
 ("2026-12-20", "top",   "Wigwam Motel and dinosaurs", 34.9026, -110.1688, "15 min · in Holbrook", "Route 66 teepee motel and roadside dinosaurs."),
 ("2026-12-21", "top",   "Giant Logs + Rainbow Forest Museum", 34.8152, -109.8658, "45 min · south entrance", "The biggest petrified logs, on a 0.4-mile loop behind the museum."),
 ("2026-12-21", "top",   "Crystal Forest + Agate Bridge", 34.8653, -109.7892, "40 min · park road", "Glittering quartz logs on a flat loop, plus a log bridging a gully."),
 ("2026-12-21", "top",   "Blue Mesa loop", 34.9381, -109.7609, "1 h · park road", "The best walk in the park: a 1-mile trail down into blue-and-purple badlands."),
 ("2026-12-21", "top",   "Newspaper Rock + Puerco Pueblo", 34.9764, -109.7938, "35 min · park road", "Hundreds of petroglyphs and a 600-year-old pueblo."),
 ("2026-12-21", "top",   "Painted Desert Inn + Kachina Point", 35.0840, -109.7880, "30 min · north end", "Red-and-pink Painted Desert views; the north visitor center."),
 ("2026-12-21", "maybe", "Meteor Crater", 35.0271, -111.0184, "1¼ h · 6 mi off I-40", "Crater nearly a mile across. Last entry before 5 PM: leave the park by 1:30."),
 ("2026-12-22", "top",   "Horseshoe Bend", 36.8791, -111.5104, "1 h · 10 min from Antelope", "1.5-mile round-trip walk to the river bend. Paid parking."),
 ("2026-12-22", "top",   "Cameron Trading Post", 35.8770, -111.4128, "45 min · US-89", "Lunch (Navajo tacos) and gas at the turn for the Grand Canyon."),
 ("2026-12-22", "maybe", "Little Colorado River Gorge", 35.9236, -111.5653, "15 min · AZ-64", "Deep side gorge just off the road. Navajo Nation fee."),
 ("2026-12-22", "top",   "Desert View Watchtower", 36.0441, -111.8264, "30 min · east entrance", "1930s stone tower with the first big view of the canyon."),
 ("2026-12-22", "top",   "Lipan + Navajo Point", 36.0331, -111.8530, "25 min · Desert View Drive", "The widest river views, from pull-outs on the drive west."),
 ("2026-12-22", "top",   "Sunset at Mather Point", 36.0617, -112.1077, "45 min · Grand Canyon Village", "Easy parking, then leave south through Williams. Yavapai Point is next door."),
 ("2026-12-23", "top",   "Red Rock Scenic Drive (Calico I)", 36.1509, -115.4404, "1½ h · timed entry", "13-mile one-way loop: Calico I and II, then High Point Overlook."),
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
S = [dict(day=d, tag=t, name=n, lat=a, lon=o, time=tm, note=nt,
          maps="https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(f"{a},{o}")) for d, t, n, a, o, tm, nt in R]
open(os.path.join(here, "..", "spots.js"), "w").write("// Generated by tools/build_spots.py. Edit that file, then rerun it.\nwindow.SPOTS = " + json.dumps(S, indent=1, ensure_ascii=False) + ";\n")
print(len(S), "spots")
