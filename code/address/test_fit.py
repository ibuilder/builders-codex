# test_fit.py - one lot, three ways to cut up the floor. How many homes, how big, and what do they earn? Feet
WIDTH, HALL_AND_WALLS = 75, 9.2           # the building, and what the corridor takes out of its depth
BACK, STREET, WALL = 24.3, 64.5, 0.65     # room for a home each side of the core, and along the street
LAND, BUILD, RENT, KEEP = 2_250_000, 527, 4.50, 0.58    # placeholders: all-in $ a sq ft, rent a sq ft, share kept

fits = {                                  # floors, how deep a home is, homes along the street side
    "Roomy":  (3, 27.9, 2),
    "Middle": (3, 27.9, 4),
    "Most":   (4, 20.4, 3),
}
print("Fit      Homes   Average   You can rent   Costs     Earns")
for name, (floors, deep, across) in fits.items():
    street_home = (STREET - WALL * (across - 1)) / across * deep
    homes = floors * (2 + across) - 1                   # the front door takes one home's place
    rentable = floors * 2 * BACK * deep + (floors * across - 1) * street_home
    gross = floors * WIDTH * (2 * deep + HALL_AND_WALLS)
    cost = LAND + gross * BUILD
    earns = rentable * RENT * 12 * KEEP / cost
    print(f"{name:8} {homes:4} {rentable / homes:6,.0f} sq ft {rentable / gross:10.0%} {cost / 1e6:12.1f}M {earns:8.1%}")
