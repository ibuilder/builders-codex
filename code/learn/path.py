# path.py - three ways into the trade, year by year. Every number is made up. Use your own
RAISE = 1.03

def college(year):
    return -14_000 if year <= 4 else 72_000 * RAISE ** (year - 5)     # tuition, less summer pay

def apprentice(year):
    steps = [42_000, 50_000, 58_000, 66_000]                          # paid while you learn
    return steps[year - 1] if year <= 4 else 84_000 * RAISE ** (year - 5)

def both(year):                                 # apprentice first, then night school for five years
    if year <= 4:
        return apprentice(year)
    if year <= 9:
        return apprentice(year) - 6_000
    return max(apprentice(year), 118_000 * RAISE ** (year - 10))

print(f"{'Money earned by':18}{'year 4':>12}{'year 10':>12}{'year 20':>12}")
for name, path in [("College first", college), ("Apprenticeship", apprentice), ("Both, in turn", both)]:
    totals = [sum(path(y) for y in range(1, end + 1)) for end in (4, 10, 20)]
    print(f"{name:18}" + "".join(f"{t:>12,.0f}" for t in totals))
