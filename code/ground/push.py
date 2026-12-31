# push.py - how hard does the ground lean on one foot of wall? A first look, never a shoring design
WATER = 62.4                                       # pounds in a cubic foot of water
def push(depth, water_at=None, dirt=120, grip=0.33, street=0):
    wet = max(0, depth - water_at) if water_at is not None else 0
    dry = depth - wet
    soil = grip * (dirt * dry**2 / 2 + dirt * dry * wet + (dirt - WATER) * wet**2 / 2)
    water = WATER * wet**2 / 2                     # water leans with its whole weight. No grip helps you
    load = grip * street * depth                   # trucks and piles of block beside the edge
    return soil, water, load
holes = [("10 ft deep, dry", dict(depth=10)), ("20 ft deep, dry", dict(depth=20)),
         ("20 ft, trucks at the edge", dict(depth=20, street=250)),
         ("20 ft, water 8 ft down", dict(depth=20, water_at=8)),
         ("20 ft, water and trucks", dict(depth=20, water_at=8, street=250))]
print(f"{'The hole':27}{'dirt':>8}{'water':>8}{'street':>8}{'total':>9}   pounds on each foot of wall")
for name, hole in holes:
    parts = push(**hole)
    print(f"{name:27}" + "".join(f"{p:8,.0f}" for p in parts) + f"{sum(parts):9,.0f}")
