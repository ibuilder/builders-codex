# valves.py - when a pipe leaks, how many rooms lose water? Count it for every pipe, then add valves. Made-up building
FLOORS, WINGS, ROOMS = 6, ("east", "west"), 4
feeds = {"riser": "street"}                                          # every pipe, and the pipe that feeds it
for f in range(1, FLOORS + 1):
    feeds[f"floor {f}"] = "riser"
    for w in WINGS:
        feeds[f"{f} {w}"] = f"floor {f}"
        for r in range(1, ROOMS + 1): feeds[f"{f} {w} room {r}"] = f"{f} {w}"
rooms = [p for p in feeds if "room" in p]

def upstream(pipe):
    while pipe in feeds: yield pipe; pipe = feeds[pipe]
def dry(leak, valves):
    """Close the first valve you come to on the way back to the street. Everything past it goes dry."""
    shut = next((p for p in upstream(leak) if p in valves), "riser")
    return sum(shut in upstream(room) for room in rooms)

plans = {"As drawn: one at the street": {"riser"},
         "And one on every floor": {"riser"} | {p for p in feeds if p.startswith("floor")},
         "And one on every wing": {"riser"} | {p for p in feeds if "room" not in p},
         "And one on every room": set(feeds)}
print(f"{len(rooms)} restrooms, {len(feeds)} pieces of pipe\n{'':30}valves   rooms dry, average leak")
for name, valves in plans.items():
    hurt = [dry(leak, valves) for leak in feeds]
    print(f"{name:30}{len(valves):4} {sum(hurt) / len(hurt):14.1f}")
