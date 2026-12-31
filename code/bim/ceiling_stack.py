# ceiling_stack.py - does it all fit above the ceiling, and who moves when it doesn't? Inches
ORDER = ["steel", "drain", "duct", "sprinkler main", "HVAC pipe", "cable tray", "water pipe", "conduit"]   # last to move, first
FLOOR_TO_FLOOR, CEILING = 14 * 12, 9 * 12

def lowest(duct_high):                         # stack it up from the bottom of the slab, at the tightest spot
    stack = {"slab and deck": 6.5, "beam and fireproofing": 22, "duct": duct_high, "insulation, both sides": 3,
             "room to hang it": 1, "sprinkler main": 5, "light and ceiling": 7}
    return FLOOR_TO_FLOOR - sum(stack.values())

wide, high = 24, 18
print(f"A {wide} x {high} duct leaves the ceiling at {lowest(high)} in. We promised {CEILING}")
while lowest(high) < CEILING:                  # same opening, flatter duct
    high -= 2
print(f"Try {wide * 18 // high} x {high}. Now it's {lowest(high)} in. Ask the engineer: a flat duct is noisier and takes more metal")

for a, b in [("conduit", "duct"), ("duct", "drain"), ("sprinkler main", "HVAC pipe"), ("steel", "duct")]:
    print(f"{a} hits {b}: the {max(a, b, key=ORDER.index)} moves")
