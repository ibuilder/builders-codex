# exits.py - how many people, how many ways out? A first look, not a code review.
FEET_PER_PERSON = {"office": 150, "store": 60, "classroom": 20, "restaurant tables": 15, "warehouse": 500}
STAIR_INCHES = 0.3                            # stair width for each person, no sprinkler credit

def check(use, area):
    people = -(-area // FEET_PER_PERSON[use])                    # always round up
    exits = 4 if people > 1000 else 3 if people > 500 else 2 if people > 49 else 1
    width = max(44, people * STAIR_INCHES / max(2, exits))       # inches for each stair
    return people, exits, width

for use, area in [("office", 22_000), ("store", 22_000), ("classroom", 22_000), ("restaurant tables", 700)]:
    people, exits, width = check(use, area)
    print(f"{use:18}{area:>7,} sq ft {people:>6,} people   {exits} way{'s' if exits > 1 else ' '} out   stairs {width:.0f} inches")
