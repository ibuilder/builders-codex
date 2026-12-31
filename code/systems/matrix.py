# matrix.py - when this happens, what must the building do? Then find what nobody tested. Made-up building
MUST = {
    "Smoke, floor 7 hall":      {"horns", "voice", "doors release", "supply fan off", "call station"},
    "Smoke, elevator lobby 7":  {"horns", "voice", "doors release", "elevators to lobby", "call station"},
    "Sprinkler flow, floor 7":  {"horns", "voice", "call station"},
    "Pull station, floor 7":    {"horns", "voice", "doors release", "call station"},
    "Valve closed, floor 7":    {"trouble light", "call station"},
}
SAW = {   # what people standing there actually wrote down
    "Smoke, floor 7 hall":      {"horns", "voice", "doors release", "call station"},
    "Smoke, elevator lobby 7":  {"horns", "voice", "doors release", "elevators to lobby", "call station"},
    "Sprinkler flow, floor 7":  {"horns", "voice", "call station"},
    "Valve closed, floor 7":    {"trouble light", "call station", "horns"},
}
failed = 0
for cause, wanted in MUST.items():
    saw = SAW.get(cause)
    if saw is None: result = "NOT TESTED"
    else:
        missing, extra = wanted - saw, saw - wanted
        words = [f"never happened: {', '.join(sorted(missing))}"] if missing else []
        words += [f"shouldn't have: {', '.join(sorted(extra))}"] if extra else []
        result = "FAIL  " + "; ".join(words) if words else "pass"
    failed += result != "pass"
    print(f"{cause:26} {result}")
print(f"\n{len(MUST) - failed} of {len(MUST)} pass. {'Call the fire marshal' if not failed else 'Do not call the fire marshal yet'}")
