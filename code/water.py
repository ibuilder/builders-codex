# water.py - follow the water through a 40-story office building (example numbers)
FLOORS, FLOOR_HEIGHT, PEOPLE = 40, 13, 2_400
AREA = 500_000                       # square feet

# 1. Pushing it up. Every foot of height costs 0.433 pounds of pressure.
PSI_PER_FOOT, MOST, LEAST = 0.433, 80, 35     # too much bursts, too little dribbles
height = FLOORS * FLOOR_HEIGHT
print(f"Pressure at the bottom to reach the roof: {height * PSI_PER_FOOT + LEAST:.0f} psi")
floors_per_zone = int((MOST - LEAST) / PSI_PER_FOOT / FLOOR_HEIGHT)
zones = -(-FLOORS // floors_per_zone)         # round up
print(f"One zone can serve {floors_per_zone} floors, so we need {zones} zones\n")

# 2. Drinking, washing and flushing
domestic = PEOPLE * 13                        # gallons a person, each work day
print(f"People use            {domestic:>8,} gallons a day")

# 3. Throwing the heat away
tons = AREA / 400                             # one ton of cooling for 400 square feet
ton_hours = tons * 10 * 0.7                   # a ten-hour day at 70% load
evaporated = ton_hours * 1.8                  # gallons that leave as vapor
for cycles in (3, 6):                         # times we reuse water before dumping it
    drained = evaporated / (cycles - 1)
    print(f"Cooling tower, {cycles} cycles {evaporated + drained:>8,.0f} gallons a hot day "
          f"({drained:,.0f} of it down the drain)")
