# fatigue.py - find the people your schedule is wearing out, before it hurts them
from datetime import datetime, timedelta
MOST_WEEK, MOST_STRAIGHT, LEAST_REST = 55, 12, 10        # hours, days, hours. Set your own, and lower is kinder

def shifts(start, out, days, first="2027-03-01"):         # days = how many shifts in a row
    d0 = datetime.fromisoformat(first)
    for n in range(days):
        day = d0 + timedelta(days=n)
        yield (day + timedelta(hours=start), day + timedelta(hours=out))

crew = {"Ana, foreman": list(shifts(6, 17, 13)), "Dev, electrician": list(shifts(6, 14.5, 5)),
        "Lou, superintendent": list(shifts(5, 19.5, 6)), "Sam, apprentice": list(shifts(7, 15.5, 5))}
for name, worked in crew.items():
    week = sum((out - start).total_seconds() / 3600 for start, out in worked[:7])
    rest = min((b[0] - a[1]).total_seconds() / 3600 for a, b in zip(worked, worked[1:]))
    why = [f"{week:.0f} hours in a week"] * (week > MOST_WEEK) + [f"{len(worked)} days straight"] * (len(worked) > MOST_STRAIGHT) \
        + [f"only {rest:g} hours between shifts"] * (rest < LEAST_REST)
    print(f"{name:20} {'SEND HOME: ' + ', '.join(why) if why else 'fine'}")
