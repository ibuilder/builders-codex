# hours_back.py - which part of your day should you automate first?
DAYS = 230                                    # working days a year
jobs = [  # what, minutes a day by hand, minutes with a tool, hours to build it. Use your own numbers
    ("Morning brief", 25, 5, 6), ("Daily report", 35, 10, 3), ("Finding the right drawing", 30, 10, 8),
    ("Photos into folders", 15, 1, 1), ("Meeting notes to actions", 20, 6, 2), ("Chasing late answers", 25, 8, 4)]
total = 0
print("                           hours back a year   pays for itself in")
for what, now, later, build in sorted(jobs, key=lambda j: j[3] * 60 / (j[1] - j[2])):
    saved = (now - later) * DAYS / 60
    total += now - later
    print(f"{what:27}{saved:12.0f}{build * 60 / (now - later):15.0f} working days")
print(f"\nAll of it: {total} minutes a day. That's {total * DAYS / 60 / 45:.0f} forty-five-hour weeks a year")
