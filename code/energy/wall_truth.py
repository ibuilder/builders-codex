# wall_truth.py - the insulation says R-20. What does the wall say?
# name, square feet, U-factor (how fast heat gets through one square foot. Lower is better)
OPAQUE = [("Insulated wall, R-20", 700, 1 / 20), ("Slab edge poking through", 40, 0.80)]
GLASS = [("Windows", 260, 0.36)]
def report(parts):
    area, leak = sum(a for _, a, _ in parts), sum(a * u for _, a, u in parts)
    for name, a, u in parts:
        print(f"  {name:26}{a / area:5.0%} of the wall {a * u / leak:5.0%} of the heat lost")
    print(f"  The whole wall works like R-{area / leak:.1f}")
print("As drawn"); report(OPAQUE + GLASS)
print("Wrap the slab edge"); report([OPAQUE[0], ("Slab edge, wrapped", 40, 0.10)] + GLASS)
print("Double the insulation instead"); report([("Insulated wall, R-40", 700, 1 / 40), OPAQUE[1]] + GLASS)
