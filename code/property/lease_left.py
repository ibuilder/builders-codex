# lease_left.py - you own the building for a while. What's "a while" worth, next to forever?
RENT, WANT = 100_000, 0.05                     # rent a year, and the return a buyer wants. Made up
forever = RENT / WANT

print(f"Forever     ${forever:>10,.0f}")
for years in (999, 99, 70, 40, 20, 5):
    worth = RENT / WANT * (1 - (1 + WANT) ** -years)
    print(f"{years:>3} years   ${worth:>10,.0f}   {worth / forever:4.0%}  {'#' * round(30 * worth / forever)}")
