# hoist_people.py - how long until everybody's at work? And does the hook have enough minutes in it?
from math import ceil

def morning(people, cars, holds=20, floors=30, tall=13, speed=300, stops=5):
    """Everybody rides to the top. Minutes until the last one steps off, and paid hours in line."""
    ride = floors * tall / speed                       # feet a minute, bottom to top
    trip = ride * 2 + 2 + stops * 0.5                  # up, down, load at the bottom, half a minute a stop
    runs = ceil(people / holds / cars)
    last = (runs - 1) * trip + trip - ride
    return last, sum(min(holds * cars, people - r * holds * cars) * r * trip for r in range(runs)) / 60

for label, people, cars in [("Everybody at 7:00, two cars", 240, 2), ("Three cars", 240, 3), ("Half at 6:30, half at 7:00", 120, 2)]:
    last, hours = morning(people, cars)
    times = 240 // people
    print(f"{label:28}last one up in {last:.0f} min. {hours * times:.0f} paid hours in line, ${hours * times * 95 * 21:,.0f} a month")

hook = 9 * 60 * 0.75                                    # a crane day, less wind, moves and lunch
wanted = {"steel, 42 pieces": 42 * 6, "deck and bolts": 8 * 7, "rebar and forms": 12 * 8, "ductwork": 6 * 9}   # picks x minutes
print(f"Hook has {hook:.0f} minutes. The trades want {sum(wanted.values())}. {'Short' if sum(wanted.values()) > hook else 'Spare'} {abs(hook - sum(wanted.values())):.0f}")
