# trust.py - an old building, and how sure we are of every piece. What has to be opened up first?
# How we know it, and how far off it could be, in inches. Made-up building
OFF_BY = {"scanned": 0.25, "taped": 0.5, "old drawing": 6, "guess": 24}
pieces = [   # name, how we know it, does new work touch it, room to be wrong in inches, days to fix if we're wrong
    ("Face of brick, north wall",   "scanned",     True,  1,  5),
    ("Second floor, top of slab",   "scanned",     True,  0.5, 8),
    ("Steel beam inside the wall",  "old drawing", True,  1,  25),
    ("Footing under column B4",     "guess",       True,  3,  40),
    ("Sewer line leaving the site", "old drawing", True,  4,  15),
    ("Roof joists, south bay",      "old drawing", False, 2,  12),
    ("Stair at the back",           "taped",       False, 2,  3),
]
ask = [(days, name, how) for name, how, touches, room, days in pieces if touches and OFF_BY[how] > room]
print("Open these up before the design is finished:")
for days, name, how in sorted(ask, reverse=True):
    print(f"  {name:28} known from: {how:12} {days} days at stake")
known = sum(how in ("scanned", "taped") for _, how, *_ in pieces)
print(f"\nMeasured by us: {known} of {len(pieces)}. The rest is somebody else's word")
print(f"Days riding on what we haven't seen: {sum(d for d, *_ in ask)}")
