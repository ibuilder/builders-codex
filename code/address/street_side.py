# street_side.py - can you build it from the street? Feet. The street is a guess until you measure it
from math import ceil, hypot
WIDE, DEEP, SIDEWALK, CRANE_OUT = 75, 50, 13, 12.3        # the building, then the crane's middle, off the curb

def plan(roof, gap=0):                                    # gap: from the building to the sidewalk
    shed = roof > 40 and gap <= roof / 2
    reach = hypot(WIDE / 2, DEEP + SIDEWALK + CRANE_OUT)  # out to the far back corner
    return shed, reach, reach - WIDE / 2

for roof in (41, 39):
    shed, reach, over = plan(roof)
    print(f"Roof at {roof} feet: sidewalk shed for the height? {'yes' if shed else 'no'}")
print(f"The crane has to reach {reach:.0f} feet, and that swings {over:.0f} feet past the lot line")
yards, truck, an_hour = 185, 10, 39
print(f"The biggest pour is {yards} yards: {ceil(yards / truck)} trucks, "
      f"one every {60 * truck / an_hour:.0f} minutes, {yards / an_hour:.1f} hours")
