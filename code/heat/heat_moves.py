# heat_moves.py - the four sums behind every mechanical room. Rules of thumb at sea level, not a design
import math
print("1. Through a wall")                                         # area x how leaky x how different
for wall, u in [("Bare concrete, 8 inches", 0.67), ("Same, with 3 inches of insulation", 0.062)]:
    print(f"   {wall:34} loses {1_000 * u * (70 - 10):7,.0f} BTU an hour through 1,000 square feet")

print("2. In the air")
heat, warmer = 240_000, 20                                         # BTU an hour to carry off, degrees
cfm = heat / (1.08 * warmer)
duct = math.sqrt(cfm / 1_200 * 4 / math.pi) * 12                   # air moving 1,200 feet a minute
print(f"   {cfm:,.0f} cubic feet a minute, in a round duct {duct:.0f} inches across")

print("3. In water")
gpm = heat / (500 * 10)                                            # water that warms up 10 degrees
pipe = math.sqrt(gpm * 0.002228 / 6 * 4 / math.pi) * 12            # water moving 6 feet a second
print(f"   {gpm:.0f} gallons a minute, in a pipe {pipe:.1f} inches across. Same heat")

print("4. Across a heat exchanger")
hot_in, hot_out, cold_in, cold_out = 180, 150, 120, 140            # degrees
a, b = hot_in - cold_out, hot_out - cold_in                        # the gap at each end, flowing opposite ways
gap = (a - b) / math.log(a / b)
print(f"   Average gap {gap:.0f} degrees, so it needs {heat / (800 * gap):.0f} square feet of plate")
