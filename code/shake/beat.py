# beat.py - every building has a beat, and so does the ground. Trouble is when they match. A toy, not a design
import math
def building(floors): return 0.1 * floors          # seconds for one sway, the old rule of thumb
def growth(beat, ground, damping=0.05):            # how much the shaking grows by the time it's in the frame
    r = beat / ground                              # 1.0 means they're dancing together
    return 1 / math.sqrt((1 - r**2)**2 + (2 * damping * r)**2)
grounds = {"rock": 0.3, "stiff soil": 0.6, "old lake bed": 2.0}      # seconds
print("floors  beat   " + "".join(f"{g:>14}" for g in grounds))
for floors in (3, 6, 12, 20, 40):
    beat = building(floors)
    print(f"{floors:4}   {beat:4.1f} s " + "".join(f"{growth(beat, g):13.1f}x" for g in grounds.values()))
