# arch.py - why the pointed arch let the walls get thin
# A teaching toy: one arch, even load, no wind. It is not a structural analysis.
load = 60          # kN on each meter of arch: the vault and the roof it carries
span = 12          # meters between the piers
spring = 20        # meters from the ground to where the arch begins
stone = 23         # kN in a cubic meter of stone
deep = 3           # meters of buttress along the wall
safety = 1.5

def push(rise):
    """Sideways push at the foot of the arch. Taller arch, less push."""
    return load * span ** 2 / (8 * rise)

def buttress(sideways):
    """How far must a plain stone buttress stick out so it doesn't tip over?"""
    down = load * span / 2                         # half the arch lands on each side
    out = 0.5
    while (stone * spring * deep * out * out / 2 + down * out / 2) < safety * sideways * spring:
        out += 0.01
    return out

for name, rise in [("Flat arch", 3), ("Round arch", 6), ("Pointed arch", 9)]:
    h = push(rise)
    print(f"{name:13} rise {rise} m   pushes out {h:4.0f} kN   needs a {buttress(h):.1f} m buttress")
