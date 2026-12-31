# flow_down.py - every promise in our contract has to land in an estimate and in a subcontract
prime = {  # what we promised the owner, what it costs on this job, who has to carry it. Made up
    "Work nights on tie-ins":            (60_000, {"Electrical", "Mechanical"}),
    "Prevailing wage":                   (410_000, {"Electrical", "Mechanical", "Drywall"}),
    "BIM coordination to LOD 350":       (95_000, {"Electrical", "Mechanical"}),
    "Ten percent held until the end":    (38_000, {"Electrical", "Mechanical", "Drywall"}),
    "Help with commissioning":           (45_000, {"Electrical", "Mechanical"}),
    "Two-year warranty":                 (25_000, {"Mechanical"})}
estimate = {"Prevailing wage", "BIM coordination to LOD 350", "Work nights on tie-ins", "Two-year warranty"}
subs = {"Electrical": {"Prevailing wage", "BIM coordination to LOD 350", "Ten percent held until the end", "Work nights on tie-ins"},
        "Mechanical": {"Prevailing wage", "BIM coordination to LOD 350", "Ten percent held until the end", "Help with commissioning"},
        "Drywall": {"Prevailing wage", "Ten percent held until the end"}}
unpriced = 0
for promise, (cost, trades) in prime.items():
    holes = sorted(t for t in trades if promise not in subs[t])
    if promise not in estimate:
        unpriced += cost
        print(f"NOT PRICED   {promise}: ${cost:,}")
    if holes:
        print(f"NOT BOUGHT   {promise}: missing from {', '.join(holes)}")
print(f"\n${unpriced:,} of promises nobody put a price on.")
