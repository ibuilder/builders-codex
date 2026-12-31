# first_calls.py - what's around the job decides who you call first. A first look, not the whole list
jobs = [
    {"name": "Nine homes on a side street", "tall": 45, "runway": 60_000},
    {"name": "Hotel by the airport",        "tall": 90, "runway": 6_500, "in_road": True},
    {"name": "Station platform",            "tall": 30, "runway": 40_000, "track": 12, "reach": 60, "public": True},
    {"name": "Hospital wing, still open",   "tall": 210, "runway": 30_000, "patients": True},
    {"name": "Bridge over a creek",         "tall": 40, "runway": 90_000, "in_road": True, "water": True, "public": True},
]
for j in jobs:
    calls = []
    slope = j["runway"] <= 20_000 and j["tall"] > j["runway"] / 100    # 1 foot up for every 100 feet away
    if j["tall"] > 200 or slope:
        calls.append("the FAA, 45 days ahead. Ask again for the crane")
    if j.get("track") is not None and j["reach"] >= j["track"] - 4:    # 4 feet from the rail counts as on the track
        calls.append("the railroad, for a flagger and a work window")
    if j.get("in_road"):
        calls.append("the road's owner, for a traffic plan")
    if j.get("patients"):
        calls.append("infection control, before any dust")
    if j.get("water"):
        calls.append("the Army Corps and the state, for a water permit")
    if j.get("public"):
        calls.append("your lawyer, for bonds and prevailing wage")
    print(j["name"])
    for c in calls or ["the building department and the neighbors, like always"]:
        print(f"    call {c}")
