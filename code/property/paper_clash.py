# paper_clash.py - clash detection for the documents on one parcel (a made-up parcel)
promises = [   # document, who it protects, what it covers, months it runs, what it says
    ("Restaurant lease", "tenant",  {"view", "trees"},        (0, 120),  "nothing may block the sign"),
    ("Forest agreement", "county",  {"trees"},                (0, 999),  "these trees stay and grow"),
    ("Cell tower lease", "carrier", {"roof", "access"},       (0, 60),   "tower and a road to reach it"),
    ("Site plan",        "city",    {"access", "parking"},    (0, 999),  "12 spaces and a drive-through"),
    ("New roof bid",     "us",      {"roof"},                 (24, 26),  "strip the roof"),
]
for i, (a, _, what_a, when_a, says_a) in enumerate(promises):
    for b, _, what_b, when_b, says_b in promises[i + 1:]:
        shared = what_a & what_b
        if shared and when_a[0] < when_b[1] and when_b[0] < when_a[1]:
            print(f"{a} and {b} both touch: {', '.join(sorted(shared))}")
            print(f"    '{says_a}' against '{says_b}'")
