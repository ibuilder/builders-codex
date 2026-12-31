# forever.py - which roof is really cheaper?
def life_cost(price, lasts, upkeep, years=60, rate=0.04):
    total = 0
    for year in range(years):
        spent = upkeep + (price if year % lasts == 0 else 0)
        total += spent / (1 + rate) ** year
    return total

print(f"Cheap roof   ${life_cost(400_000, 15, 9_000):,.0f}")
print(f"Better roof  ${life_cost(560_000, 30, 5_000):,.0f}")
