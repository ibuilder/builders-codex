# steps.py - a project step counter that respects people. Crews only, never names
from statistics import mean
STEP = 2.5                                    # feet
PACE = 3                                      # miles an hour
SMALLEST = 5                                  # hide any group small enough to guess who's who
crews = {   # steps in a shift, one number a person, from people who chose to join. Made up
    "Trailer staff": [3100, 4200, 2600, 5000, 3600, 2900],
    "Drywall":       [16200, 15100, 17400, 14900, 16600, 15800],
    "Electrical":    [12100, 11400, 13000, 12600, 11900],
    "Survey":        [14000, 15500]}
for crew, steps in crews.items():
    if len(steps) < SMALLEST:
        print(f"{crew:14} not shown, only {len(steps)} people")
        continue
    average = mean(steps)
    note = "walk the job with them" if average < 5000 else "find out what they're walking for" if average > 14000 else "fine"
    print(f"{crew:14}{average:8,.0f} steps  {average * STEP / 5280:4.1f} miles   {note}")
before, after, people = 16_000, 12_400, 6     # drywall, after the board was stocked on their floor
hours = (before - after) * STEP / 5280 / PACE * people
print(f"\nStocking board on the floor took {before - after:,} steps off each person: {hours:.1f} crew hours a day back")
