# as_built.py - measure from the finished wall, before the tile setter leaves town. Inches
ADA  = {"toilet center to wall": (16, 18), "top of seat": (17, 19), "grab bar height": (33, 36),
        "highest switch, side reach": (15, 48), "door clear opening": (32, 999), "sink rim": (0, 34)}
UFAS = {"toilet center to wall": (18, 18), "highest switch, side reach": (9, 54)}
both = {k: (max(lo, UFAS.get(k, (lo, hi))[0]), min(hi, UFAS.get(k, (lo, hi))[1])) for k, (lo, hi) in ADA.items()}
room = {"toilet center to wall": 17.25, "top of seat": 17.5, "grab bar height": 36.5,
        "highest switch, side reach": 48, "door clear opening": 31.5, "sink rim": 34}
for what, size in room.items():
    lo, hi = ADA[what]
    ada = "ok" if lo <= size <= hi else f"FIX, {lo} to {hi}" if hi < 999 else f"FIX, {lo} or more"
    lo2, hi2 = both[what]
    note = "" if lo2 <= size <= hi2 or ada != "ok" else f"   but UFAS too means {lo2} to {hi2}"
    print(f"{what:28} {size:6} {ada}{note}")
