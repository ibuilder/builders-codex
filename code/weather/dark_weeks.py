# dark_weeks.py - the building only closes for a while each year. What fits? Made-up job
CLOSED = 20                                    # weeks we get the building to ourselves each year
KEEP = 3                                       # weeks at the end for testing, cleaning and inspections. Never spend these
# name, weeks closed, weeks behind a wall while it's open, what must come first
work = [
    ("New risers and power",   5,  8, None),
    ("Lower seats",            9,  4, "New risers and power"),
    ("Upper seats",           11,  6, "Lower seats"),
    ("Hang the bridges",       8, 12, "Upper seats"),
    ("New lobby",              6, 10, None),
]
year, room, done, plan = 1, CLOSED - KEEP, {}, {1: []}
for name, dark, behind, first in work:
    if dark > room:                            # doesn't fit. Open the building, wait a year
        year += 1; room = CLOSED - KEEP; plan[year] = []
    room -= dark; plan[year].append(f"{name} ({dark})"); done[name] = year
    if first: assert done[first] <= year, f"{name} is before {first}"
for y, jobs in plan.items():
    used = sum(int(j.split("(")[1][:-1]) for j in jobs)
    print(f"Closing {y}: {', '.join(jobs)}")
    print(f"  {used} weeks used, {CLOSED - KEEP - used} spare, {KEEP} kept for opening night")
print(f"Behind the wall, while it's open: {sum(b for _, _, b, _ in work)} weeks")
print(f"All of it with the building closed: {sum(d + b for _, d, b, _ in work)} weeks straight, and no games")
