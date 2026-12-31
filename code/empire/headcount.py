# headcount.py - Bowser's four rounds a day, and the one question that matters in a fire
signed_in = {"Ana": "Steel", "Ben": "Steel", "Cy": "Electric", "Dee": "Electric", "Eli": "Plumbing"}
timesheet = {"Ana": 8, "Ben": 8, "Cy": 8, "Dee": 8, "Eli": 8, "Finn": 8}     # what the foremen want paid
rounds = {"8:30": {"Ana", "Ben", "Cy", "Dee", "Eli"}, "10:30": {"Ana", "Ben", "Cy", "Dee"},
          "1:30": {"Ana", "Cy", "Dee"}, "3:30": {"Ana", "Cy", "Dee"}}
signed_out = {"Eli"}
for name, hours in timesheet.items():
    seen = sum(name in people for people in rounds.values())
    if name not in signed_in:
        print(f"{name}: {hours} hours on the timesheet, never signed in. Ask the foreman")
    elif seen < len(rounds):
        print(f"{name}: {hours} hours on the timesheet, seen {seen} of {len(rounds)} rounds. Go ask before you assume")
inside = [n for n in signed_in if n not in signed_out]
print("If the alarm rings now, find:", ", ".join(inside))
