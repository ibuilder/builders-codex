# clear_zones.py - model the air you need, then look for whoever's standing in it. Feet
def panel_zone(to_ground, across, width, height):          # NEC 110.26, 600 volts and under
    row = 0 if to_ground <= 150 else 1
    depth = ((3, 3, 3), (3, 3.5, 4))[row][("nothing", "grounded wall", "live parts").index(across)]
    return depth, max(width, 2.5), max(height, 6.5)
def box(x, y, z, dx, dy, dz): return (x, x + dx, y, y + dy, z, z + dz)
def hits(a, b): return all(a[i] < b[i + 1] and b[i] < a[i + 1] for i in (0, 2, 4))
def grow(b, by): return tuple(v + (by if i % 2 else -by) for i, v in enumerate(b))   # insulation all around

depth, width, high = panel_zone(277, "grounded wall", 2, 7)
zones = {"working space, NEC 110.26(A)": box(10, 0.5, 0, width, depth, high),
         "space above the panel, NEC 110.26(E)": box(10, 0, 7, 2, 0.5, 6),
         "clear space under the sprinkler, NFPA 13": box(18, 3, 8, 2, 2, 1.5)}
model = {"Panel LP-3": box(10, 0, 0, 2, 0.5, 7), "Chilled water pipe": box(5, 0.55, 9, 20, 0.4, 0.4),
         "Mop sink": box(11.8, 2, 0, 2, 2, 3), "Supply duct": box(0, 6, 9, 30, 2, 1.5),
         "Beam": box(0, 8.1, 9.8, 30, 0.6, 1.5), "Cable tray": box(16, 2, 8.6, 6, 1.5, 0.3)}
wrap = {"Chilled water pipe": 0.125, "Supply duct": 0.125}
real = {n: grow(b, wrap.get(n, 0)) for n, b in model.items()}
print(f"Panel needs {depth} ft deep, {width} ft wide, {high} ft high\nTouching:")
names = list(real)
for i, a in enumerate(names):
    for b in names[i + 1:]:
        if hits(real[a], real[b]):
            print(f"  {a} and {b}{'' if hits(model[a], model[b]) else ', once you add the insulation'}")
print("In the way:")
for zone, air in zones.items():
    for name, thing in real.items():
        if hits(air, thing) and name != "Panel LP-3":
            print(f"  {name} is in the {zone}")
