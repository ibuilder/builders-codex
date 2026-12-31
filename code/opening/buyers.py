# buyers.py - a sales list that tells you who to call today. Made-up people
from datetime import date
TODAY = date(2027, 5, 3)
STEPS = {"Asked": 0.05, "Toured": 0.15, "Applied": 0.50, "Contract out": 0.80, "Signed": 1.00}    # share who end up buying
people = [("Home 4C", "Applied", 685_000, date(2027, 4, 18)), ("Home 7A", "Toured", 910_000, date(2027, 4, 30)),
          ("Home 2F", "Contract out", 540_000, date(2027, 4, 21)), ("Home 9B", "Signed", 1_150_000, date(2027, 4, 2)),
          ("Home 5D", "Asked", 720_000, date(2027, 5, 1)), ("Home 6E", "Toured", 760_000, date(2027, 4, 9))]
expect = sum(price * STEPS[step] for _, step, price, _ in people)
print(f"On the list ${sum(p[2] for p in people):,}. Expect about ${expect:,.0f}. Signed ${sum(p[2] for p in people if p[1] == 'Signed'):,}")
print("Call today:")
for home, step, price, last in sorted(people, key=lambda p: p[3]):
    quiet = (TODAY - last).days
    if step != "Signed" and quiet >= 7: print(f"  {home}: {step.lower()}, quiet for {quiet} days, ${price:,}")
