# waiver_check.py - before the check goes out: who worked, who signed, and did they sign the right thing?
payees = [  # name, hired by, this month's bill, waiver sent with it, last month's check, waiver for that one
    ("Ace Electric",   "us",           48_200, "conditional",   41_000, "unconditional"),
    ("Big Mechanical", "us",          212_000, "unconditional", 180_000, "unconditional"),
    ("Reliable Roof",  "us",           36_500, "conditional",   90_000, None),
    ("Valve Supply",   "Big Mechanical", 61_000, None,           0,     None),
]
hold = 0
for name, boss, bill, sent, last, proof in payees:
    fix = []
    if sent is None:
        fix.append("no waiver for this bill")
    if sent == "unconditional":
        fix.append("signed as paid before the money moved. Send it back for a conditional")
    if last and proof != "unconditional":
        fix.append(f"last month's ${last:,} was paid and nobody signed for it")
    if fix and boss != "us":
        fix.append(f"hired by {boss}, so call them too")
    if fix:
        hold += bill
    print(f"{name:15} ${bill:>8,}  {'ok' if not fix else 'STOP'}")
    for f in fix:
        print(f"    {f}")
print(f"Holding ${hold:,} until the paper is right")
