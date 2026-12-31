# heads.py - why is that thing on the ceiling right there? Check sprinklers and smoke detectors. Not a design
import json, math, pathlib
room = json.loads((pathlib.Path(__file__).parent / "room.json").read_text())
W, D, heads = room["wide"], room["deep"], room["sprinklers"]
MOST_APART, MOST_AREA = 15, 225                         # NFPA 13, ordinary spray head, light hazard, smooth ceiling
BESIDE = [(1, 0), (1.5, 2.5), (2, 3.5), (2.5, 5.5), (3, 7.5), (3.5, 9.5), (4, 12), (4.5, 14), (5, 16.5)]   # beam rule

def reach(here, others, wall):
    """The room this head has to cover in one direction: to the next head, or twice the way to the wall."""
    after = [o for o in others if o > here]; before = [o for o in others if o < here]
    return max(min(after) - here if after else 2 * (wall - here), here - max(before) if before else 2 * here)
print("Sprinklers")
soffit, wrong = room["soffit"], {}
def flag(x, why): wrong.setdefault(why, []).append(x)
for x, y in heads:
    across, along = reach(x, [a for a, b in heads if b == y], W), reach(y, [b for a, b in heads if a == x], D)
    gap = max(soffit["from"] - x, x - soffit["to"])                              # feet to the side of the soffit
    above = soffit["below_ceiling"] - room["sprinkler_below_ceiling"]            # inches the head sits above its bottom
    allowed = next((inches for feet, inches in BESIDE if gap < feet), 18)
    far = max(across, along)
    if far > MOST_APART: flag(x, f"must reach {far / 2:.1f} feet to the wall. The most is 7.5")
    if across * along > MOST_AREA: flag(x, "covers too much floor")
    if above > allowed: flag(x, f"is {gap} feet from the soffit and {above} inches above its bottom. The most is {allowed}")
for why, which in wrong.items(): print(f"  {len(which)} heads at {which[0]} feet: each one {why}")

print("Smoke detectors")
eyes, REACH = room["smoke_detectors"], 0.7 * 30         # NFPA 72, smooth ceiling, 30-foot spacing
print(f"  One for every 900 square feet says {math.ceil(W * D / 900)}. We have {len(eyes)}")
def farthest(eyes): return max(min(math.dist((x, y), e) for e in eyes) for x in range(W + 1) for y in range(D + 1))
print(f"  The farthest corner is {farthest(eyes):.1f} feet from one. The most is {REACH:.0f}")
for e in eyes:
    near = min(math.dist(e, a) for a in room["air_supplies"])
    if near < 3: print(f"  The one at {e[0]} feet is {near:.1f} feet from an air supply. Clean air blows the smoke away")
print(f"  Three in a row at 8, 24 and 40 feet make it {farthest([(8, 18), (24, 18), (40, 18)]):.1f}")
