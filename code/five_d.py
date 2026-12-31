# five_d.py - a tiny 5D model: parts, prices and dates that know each other
from collections import defaultdict

# The model: each part has an ID, a kind and a quantity measured from its shape
parts = [
    ("COL-01", "column", 6.0), ("COL-02", "column", 6.0), ("SLB-01", "slab", 90.0),
    ("CWL-01", "curtain wall", 240.0), ("DCT-01", "duct", 60.0), ("PMP-01", "pump", 1.0),
]
# The estimate: a price and a cost code for each KIND of part
rates = {"column": (950, "03-3000"), "slab": (780, "03-3000"),
         "curtain wall": (1450, "08-4400"), "duct": (310, "23-3000")}
# The schedule: which activity installs it, and in which month it starts and ends
schedule = {"column": ("A100", 1, 1), "slab": ("A110", 1, 2),
            "curtain wall": ("A200", 3, 4), "duct": ("A300", 3, 3), "pump": ("A310", 4, 4)}
# The field: share of each part really installed at the end of month 3
done = {"COL-01": 1.0, "COL-02": 1.0, "SLB-01": 1.0, "CWL-01": 0.25, "DCT-01": 1.0}
paid = 262_000                       # what it has cost us so far
today = 3

planned, by_code, earned = defaultdict(float), defaultdict(float), 0
for part, kind, quantity in parts:
    if kind not in rates:
        print(f"NOT PRICED: {part} ({kind}) is in the model and in nobody's budget")
        continue
    rate, code = rates[kind]
    cost = quantity * rate
    activity, start, end = schedule[kind]
    by_code[code] += cost
    for month in range(start, end + 1):
        planned[month] += cost / (end - start + 1)
    earned += cost * done.get(part, 0)

print("\nBudget by cost code")
for code, cost in sorted(by_code.items()):
    print(f"  {code}  ${cost:>9,.0f}")
print("\nCash the plan calls for")
running = 0
for month in sorted(planned):
    running += planned[month]
    print(f"  Month {month}   ${planned[month]:>9,.0f}   running total ${running:>9,.0f}")

plan_to_date = sum(v for m, v in planned.items() if m <= today)
print(f"\nEnd of month {today}: planned ${plan_to_date:,.0f}, earned ${earned:,.0f}, paid ${paid:,.0f}")
print(f"  Schedule: {earned / plan_to_date:.2f}   Cost: {earned / paid:.2f}   (1.00 is on plan)")
