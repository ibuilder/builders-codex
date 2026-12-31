# ledger.py - is it a savings, or a hole? Then watch the contingency against the work that's left. Made up, $1,000s
JOB, CONTINGENCY = 40_000, 1_200
bought = [  # trade, in our budget, what we signed for, what the sub left out that we still have to buy
    ("Steel",      6_200, 5_950,   0),
    ("Concrete",   5_400, 5_480,   0),
    ("Skin",       4_800, 4_500, 180),
    ("Mechanical", 7_300, 7_150,   0),
    ("Electrical", 4_600, 4_350, 120),
]
looks = sum(budget - signed for _, budget, signed, _ in bought)
holes = sum(left_out for *_, left_out in bought)
real  = looks - holes
for trade, budget, signed, left_out in bought:
    note = f"  but {left_out} still to buy" if left_out else ""
    print(f"{trade:<11}{budget - signed:>5}{note}")
print(f"Looks like {looks} saved. Really {real}. And drywall isn't bought yet\n")

spent = [  # share of the work done, dollars, what for
    (0.08, 160, "a drain nobody's scope had"),
    (0.30, 310, "overtime, so the crane could leave"),
    (0.35, 550, "drywall came in high"),
    (0.60, 420, "doors that fought the ductwork"),
]
kept, gave = CONTINGENCY + real, CONTINGENCY     # one team saved it. The other bought a nicer lobby
print(f"{'work done':>9}{'kept it':>9}{'gave it away':>14}   share of the work left")
for done, dollars, why in spent:
    kept, gave = kept - dollars, gave - dollars
    cover = kept / (JOB * (1 - done))
    print(f"{done:>9.0%}{kept:>9}{gave:>14}   {cover:.1%}{'  LOW' if cover < 0.03 else '':<5} {why}")
