# way_out.py - take a restaurant apart: who's in it, how far is the door, and what if one door is on fire?
import heapq, json, math, pathlib
room = json.loads((pathlib.Path(__file__).parent / "room.json").read_text())
W, D, doors = room["wide"], room["deep"], room["doors"]
people = -(-W * D // room["feet_per_person"])              # always round up
print(f"{people} people. {'Two ways out, at least' if people > 49 else 'One way out is allowed'}")

print("\nAre the doors far enough apart?")
diagonal = math.hypot(W, D)
for i, a in enumerate(doors):
    for b in doors[i + 1:]:
        apart = math.hypot(a["x"] - b["x"], a["y"] - b["y"])
        say = "yes" if apart >= diagonal / 2 else "only with sprinklers" if apart >= diagonal / 3 else "no, they count as one"
        print(f"  {a['name']} and {b['name']}: {apart:.0f} feet of the {diagonal / 2:.0f} we want. {say}")

def blocked(x, y): return any(l <= x < l + w and b <= y < b + d for l, b, w, d in room["tables"])
def walk(open_doors):
    """Feet to the nearest open door from every square foot of floor, walking around the tables."""
    far, line = {}, [(0, min(d["x"], W - 1), min(d["y"], D - 1)) for d in open_doors]
    while line:
        feet, x, y = heapq.heappop(line)
        if (x, y) in far or not (0 <= x < W and 0 <= y < D) or blocked(x, y): continue
        far[x, y] = feet
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx or dy: heapq.heappush(line, (feet + math.hypot(dx, dy), x + dx, y + dy))
    return max(far.values())
def seconds(crowd, door):                               # a crowd squeezing through one door, metric inside
    return crowd / (1.3 * (door["clear"] * 0.0254 - 0.3))

front, patio, side = doors
print("\nHow far, and how long?")
for name, use, share in [("Everybody splits evenly", [front, side], 1 / 2),
                         ("Two of three pick the front", [front, side], 2 / 3), ("Fire at the front door", [side], 1)]:
    out = seconds(people * share, front)
    print(f"  {name:28} farthest walk {walk(use):3.0f} feet, last one out in {out:4.0f} seconds")
