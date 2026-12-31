# round_trip.py - one submittal, by mail and by portal. Every number is an estimate. Use your own
STEPS = [  # step, days by mail, days by portal
    ("Sub sends it to the contractor", 3, 0), ("Contractor checks and stamps it", 4, 3), ("Contractor sends it to the architect", 3, 0),
    ("Architect logs it, sends it to the engineer", 4, 0), ("Engineer reviews it", 10, 10), ("Back to the architect, who adds his notes", 4, 1),
    ("Back to the contractor", 3, 0), ("Back to the sub", 3, 0)]
LEAD = 70                                          # working days to build it and ship it
for way, col in (("Mail", 1), ("Portal", 2)):
    trip = sum(step[col] for step in STEPS)
    print(f"{way:7} one trip {trip:2} days   two trips {trip * 2:2} days   on site after {trip * 2 + LEAD} days")
print(f"\nSomebody was reading it for {sum(s[2] for s in STEPS)} days either way. The rest was travel.")
