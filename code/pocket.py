# pocket.py - the field math you do on a piece of plywood
import math
def concrete(length, width, inches, waste=0.05):
    yards = length * width * inches / 12 / 27 * (1 + waste)
    return yards, math.ceil(yards / 10)                    # ten yards to a truck
def sling(load, legs, angle):                              # angle is measured up from the load, not down from the hook
    return load / legs / math.sin(math.radians(angle))
def ladder(height):                                        # one foot out for each four feet of ladder
    return height / math.sqrt(15)

yards, trucks = concrete(60, 40, 6)
print(f"Slab 60 x 40 ft, 6 in thick: {yards:.1f} yards, {trucks} trucks, {yards * 4050 / 2000:.0f} tons of concrete")
for angle in (90, 60, 45, 30):
    print(f"5,000 lb on two slings at {angle} degrees: {sling(5000, 2, angle):,.0f} lb in each leg")
print(f"Ladder to a 16 ft landing: feet {ladder(16):.1f} ft out, top 3 ft past the landing")
