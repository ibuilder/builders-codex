# holes.py - who pays if it goes wrong this month? Lay the policies on the schedule and look for holes. Made up
policies = {  # what it answers for: (policy, first month, last month)
    "a bad deed":              [("title insurance", 5, 999)],
    "old oil in the ground":   [("site pollution", 5, 64)],
    "a mistake in design":     [("architect's professional", 4, 40)],
    "fire in the building":    [("builder's risk", 14, 33), ("permanent property", 36, 999)],
    "a stranger gets hurt":    [("our general liability", 1, 999)],
    "rent lost to a fire":     [("delay cover on builder's risk", 14, 33), ("rental income", 36, 999)],
}
bad_days = [  # month, what happens, what it is
    (6,  "The seller's brother shows up with a deed",    "a bad deed"),
    (12, "Digging finds a tank nobody knew about",       "old oil in the ground"),
    (22, "A torch starts a fire on the roof",            "fire in the building"),
    (34, "Pipe bursts. Tenants moved in last week",      "fire in the building"),
    (37, "A walker trips on the new sidewalk",           "a stranger gets hurt"),
    (52, "A beam was drawn too small. We just found it", "a mistake in design"),
]
for month, story, kind in bad_days:
    who = [name for name, first, last in policies[kind] if first <= month <= last]
    print(f"Month {month:>2}  {story:<46}{who[0] if who else 'NOBODY. That one is yours'}")

print("\nHoles in the calendar")
for kind, rows in policies.items():
    for (a, _, end), (b, start, _) in zip(rows, rows[1:]):
        if start > end + 1:
            print(f"  {kind}: nothing from month {end + 1} to {start - 1}, between {a} and {b}")
