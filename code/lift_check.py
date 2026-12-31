# lift_check.py - questions to answer BEFORE the qualified people approve a pick. It approves nothing.
SAFE_FROM_LINE = [(50, 10), (200, 15), (350, 20), (500, 25), (750, 35), (1000, 45)]     # kilovolts, feet

def check(name, load, rigging, chart, wind, wind_limit, reaction, pad, soil, line_kv=None, line_feet=None):
    lifted = load + rigging                          # hook block, slings and spreader count too
    pressure = reaction / pad                        # pounds on each square foot under one outrigger pad
    stop, ask = [], []
    share = lifted / chart                           # chart = the number a person read for THIS radius and setup
    if share > 1: stop.append(f"{share:.0%} of the chart")
    elif share > 0.75: ask.append(f"{share:.0%} of the chart, so treat it as a critical pick")
    if wind >= wind_limit: stop.append(f"wind {wind} mph, limit {wind_limit}")
    if pressure > soil: stop.append(f"pad pushes {pressure:,.0f} pounds a square foot, ground holds {soil:,}")
    if line_feet is not None:
        need = 20 if line_kv is None else next(feet for kv, feet in SAFE_FROM_LINE if line_kv <= kv)
        if line_feet < need: stop.append(f"{line_feet} feet from a wire, need {need}")
        elif line_kv is None: ask.append("wire voltage unknown. Call the utility")
    print(f"{name:16}{'STOP' if stop else 'ASK' if ask else 'READY FOR REVIEW':18}{'; '.join(stop + ask)}")

check("Rooftop unit",  9_000, 1_100, 14_500, 12, 25, 48_000, 16, 4_000)
check("Precast panel", 21_000, 1_900, 27_500, 12, 25, 72_000, 25, 4_000)
check("Steel bundle",  6_000,   700, 16_000, 27, 25, 40_000, 16, 4_000)
check("Pipe rack",     7_500,   900, 15_000, 10, 25, 52_000, 9, 4_000, line_kv=69, line_feet=13)
