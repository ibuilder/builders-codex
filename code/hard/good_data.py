# good_data.py - same question, same math. The only difference is what we fed it
from statistics import median

# "How many days does a floor of drywall take?" Straight from ten old jobs
raw = ["9", "10", "", "8", "90", "11", "ten", "9", "-2", "10"]

days, thrown_out = [], []
for entry in raw:
    if entry.isdigit() and 3 <= int(entry) <= 30:       # a real number, and a believable one
        days.append(int(entry))
    else:
        thrown_out.append(entry or "blank")

careless = [int(e) for e in raw if e.lstrip("-").isdigit()]
print(f"Careless answer: {sum(careless) / len(careless):.0f} days")
print(f"Careful answer:  {median(days):.0f} days, from {len(days)} good records")
print("Go ask about:   ", ", ".join(thrown_out))
if len(days) < 5:
    print("Too few to trust. Say so")
