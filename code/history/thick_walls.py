# thick_walls.py - why brick stopped going up. The Monadnock's own walls, carried to taller buildings
TOP, BOTTOM, STORIES = 18, 72, 16              # inches at the top, inches at the street, floors
step = (BOTTOM - TOP) / (STORIES - 1)          # how much thicker the wall gets, each floor down
LOT = 60                                       # feet. A made-up square lot
print(f"The wall grows {step:.1f} inches a floor\n{'floors':>6} {'wall at the street':>20} {'street floor left':>19}")
for floors in (5, 10, 16, 30, 50):
    wall = (TOP + step * (floors - 1)) / 12    # feet
    inside = LOT - 2 * wall                    # a wall on each side
    print(f"{floors:6} {wall:17.1f} ft {inside ** 2 / LOT ** 2:18.0%}")
