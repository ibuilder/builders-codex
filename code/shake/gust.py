# gust.py - what does wind do to a plain box? Rough numbers to get a feeling. The engineer uses ASCE 7
SPEED, WIDE, STORY = 115, 100, 13                  # miles an hour, feet, feet
def pressure(height):                              # pounds on a square foot, in a built-up town
    slower_down_low = 2.01 * (max(height, 15) / 1200) ** (2 / 7)
    return 0.00256 * SPEED**2 * slower_down_low * 0.85 * 1.3
print(f"{'floors':>6}{'top, psf':>10}{'push, tons':>12}{'tipping, foot-tons':>21}")
for floors in (5, 10, 20, 40):
    push = tip = 0
    for f in range(floors):
        middle = (f + 0.5) * STORY
        force = pressure(middle) * WIDE * STORY / 2000
        push, tip = push + force, tip + force * middle
    print(f"{floors:6}{pressure(floors * STORY):10.0f}{push:12,.0f}{tip:21,.0f}")
