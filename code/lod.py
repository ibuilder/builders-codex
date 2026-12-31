# lod.py - what can you trust each part of the model for?
STEPS = [(200, "placed"), (300, "measured"), (350, "connected"), (400, "fabricated")]

def level(part):
    """Each step needs the one before it. Pretty but in the wrong place is still 200."""
    if part.get("verified_by") and part.get("accuracy"):
        return 500                               # somebody went and measured the real thing
    reached = 100
    for lod, needs in STEPS:
        if not part.get(needs):
            break
        reached = lod
    return reached

parts = {
    "Beam B-12":     dict(placed=1, measured=1, connected=1, fabricated=1),
    "Duct main D-3": dict(placed=1, measured=1, connected=1),
    "Fancy chiller": dict(placed=1, fabricated=1),            # every bolt modeled, location guessed
    "Valve V-88":    dict(verified_by="J. Ruiz, 2027-03-02", accuracy="1/4 inch"),
    "Old riser":     dict(verified_by="from the 1974 drawings"),
}
contract = {"Beam B-12": 400, "Duct main D-3": 350, "Fancy chiller": 350, "Valve V-88": 500, "Old riser": 500}

for name, part in parts.items():
    have, need = level(part), contract[name]
    print(f"{name:14} is {have}, contract says {need}   {'ok' if have >= need else 'SHORT'}")
