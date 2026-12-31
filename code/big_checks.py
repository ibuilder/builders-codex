# big_checks.py - thirty years of big checks for a 200-home building, and what to put away for them
HOMES, YEARS, PRICES_RISE = 200, 30, 0.03
parts = [  # part, years it lasts, cost today. Lives from Fannie Mae's table. Prices are made up
    ("Hall carpet", 5, 90_000),        ("Outside paint", 8, 260_000),
    ("Refrigerators", 10, 180_000),    ("Fire alarm panel", 15, 150_000),
    ("Elevator controls", 15, 320_000), ("Flat roof", 20, 700_000),
    ("Boilers", 25, 400_000),          ("Parking lot", 25, 240_000),
    ("Windows", 30, 1_900_000),        ("Elevator machines", 30, 450_000)]
bill = {y: sum(cost * (1 + PRICES_RISE) ** y for _, life, cost in parts if y % life == 0) for y in range(1, YEARS + 1)}

def lowest(first_year):                          # save this much, 3% more each year. How low does the account go?
    cash = low = 0
    for y in bill:
        cash += first_year * (1 + PRICES_RISE) ** (y - 1) - bill[y]
        low = min(low, cash)
    return low

save = next(s for s in range(0, 1_000_000, 1_000) if lowest(s) >= 0)
print(f"All the big checks in {YEARS} years: ${sum(bill.values()) / 1e6:.1f} million")
for y in sorted(bill, key=bill.get, reverse=True)[:4]:
    names = ", ".join(n for n, life, _ in parts if y % life == 0)
    print(f"  Year {y}: ${bill[y] / 1e6:4.2f} million  {names}")
print(f"Start by saving ${save:,} a year, or ${save / HOMES:,.0f} a home, and raise it 3% a year")
print(f"Save half that and the account ends up ${-lowest(save / 2) / 1e6:.1f} million short")
