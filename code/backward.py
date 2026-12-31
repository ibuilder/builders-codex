# backward.py - plan the end of the job from the occupancy date back
from datetime import date, timedelta

occupancy = date(2028, 6, 30)
holidays = {date(2028, 1, 17), date(2028, 2, 21), date(2028, 5, 29), date(2028, 6, 19)}

# name: (working days, [what this must finish before])
steps = {
    "TCO issued":                        (5,  []),
    "Final building inspections":        (10, ["TCO issued"]),
    "Elevator final inspection":         (5,  ["Final building inspections"]),
    "FIRE ALARM ACCEPTANCE TEST":        (3,  ["Final building inspections"]),
    "Fix list and retest allowance":     (10, ["FIRE ALARM ACCEPTANCE TEST"]),
    "Full pre-test, every device":       (10, ["Fix list and retest allowance"]),
    "Fire alarm programming":            (15, ["Full pre-test, every device"]),
    "Smoke control and fan shutdown":    (8,  ["Full pre-test, every device"]),
    "Elevator recall wired and tested":  (5,  ["Full pre-test, every device", "Elevator final inspection"]),
    "Sprinkler flow and tamper wired":   (5,  ["Full pre-test, every device"]),
    "Fire pump acceptance test":         (3,  ["Full pre-test, every device"]),
    "Generator load and transfer test":  (3,  ["Full pre-test, every device"]),
    "Devices, horns and strobes trimmed": (15, ["Fire alarm programming"]),
    "Ceilings closed":                   (20, ["Devices, horns and strobes trimmed"]),
    "Above-ceiling inspections":         (5,  ["Ceilings closed"]),
    "Permanent power on":                (5,  ["Fire alarm programming", "Smoke control and fan shutdown",
                                               "Fire pump acceptance test"]),
    "Hydrostatic test, sprinkler":       (5,  ["Above-ceiling inspections"]),
    "Walls closed":                      (20, ["Above-ceiling inspections"]),
    "In-wall inspections":               (5,  ["Walls closed"]),
    "Fire alarm conduit and wire":       (30, ["In-wall inspections"]),
    "Building watertight":               (1,  ["Walls closed", "Fire alarm conduit and wire"]),
}

def back_up(day, working_days):
    """Step back through the calendar, skipping weekends and holidays."""
    while working_days > 0:
        day -= timedelta(days=1)
        if day.weekday() < 5 and day not in holidays:
            working_days -= 1
    return day

start = {}
def latest_start(name):
    if name not in start:
        days, before = steps[name]
        must_finish = min([latest_start(n) for n in before], default=occupancy)
        start[name] = back_up(must_finish, days)
    return start[name]

for name in steps:
    latest_start(name)

print(f"Occupancy {occupancy:%b %d, %Y}. Start each of these NO LATER than:")
for name in sorted(steps, key=start.get):
    print(f"  {start[name]:%b %d, %Y}  {name}")
