# count.py - how many accessible spaces and homes?
import math
STEPS = [(25, 1), (50, 2), (75, 3), (100, 4), (150, 5), (200, 6), (300, 7), (400, 8), (500, 9)]
def parking(total):                             # 2010 ADA Standards, table 208.2
    need = next((n for top, n in STEPS if total <= top), None)
    if need is None:
        need = math.ceil(total * 0.02) if total <= 1000 else 20 + math.ceil((total - 1000) / 100)
    return need, math.ceil(need / 6)            # and how many of those are for vans
def hud_homes(total):                           # Section 504, new building, HUD money
    return max(1, math.ceil(total * 5 / 100)), max(1, math.ceil(total * 2 / 100))
for lot in (20, 120, 640):
    need, vans = parking(lot)
    print(f"{lot:4} parking spaces: {need} accessible, {vans} of them for vans")
wheels, senses = hud_homes(50)
print(f"  50 homes: {wheels} for people who use wheelchairs, {senses} more for hearing or vision")
remodel = 400_000
print(f"${remodel:,} remodel: be ready to spend up to ${remodel * 20 // 100:,} more on the way in, the restroom and the phone")
