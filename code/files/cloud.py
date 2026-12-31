# cloud.py - a point cloud is only a long list of dots. Find where the real pipe left the drawing. Made-up scan
import random
random.seed(7)
def scan(feet):                                 # pretend scanner: 200 dots on each foot of pipe, off by a hair
    for foot in range(feet):
        moved = 0 if foot < 24 else 8           # the fitter jogged 8 inches to miss a beam, and told nobody
        for _ in range(200): yield foot + random.random(), 60 + moved + random.gauss(0, 0.12), 114 + random.gauss(0, 0.12)
dots = list(scan(40))                           # feet along the hall, then inches from the wall and off the floor
print(f"{len(dots):,} dots. The first one: {dots[0][0]:.2f}, {dots[0][1]:.2f}, {dots[0][2]:.2f}")
DRAWN, CLOSE_ENOUGH = 60, 0.5                   # the model says 60 inches off the wall, all the way down
for start in range(0, 40, 8):
    here = [d[1] for d in dots if start <= d[0] < start + 8]
    off = abs(sum(here) / len(here) - DRAWN)
    say = "" if off <= CLOSE_ENOUGH else "   the model is wrong here"
    print(f"  {start:2} to {start + 8:2} feet: off by {off:.1f} inches{say}")
