# height.py - how tall should it be? (made-up numbers, real logic)
lot_sf          = 20_000
land            = 60_000_000
rent_per_sf     = 78.00        # a year, after vacancy and expenses
base_cost_sf    = 480.00       # to build a square foot on the ground floor
extra_per_floor = 0.011        # each floor up costs 1.1% more: wind, pumps, hoisting
core_sf         = 2_600        # stairs, risers, toilets
shaft_sf        = 75           # elevator space every added floor takes from every floor

def deal(floors):
    rentable = max(0, lot_sf - core_sf - shaft_sf * floors) * floors
    build = sum(lot_sf * base_cost_sf * (1 + extra_per_floor * f) for f in range(floors))
    return rentable * rent_per_sf / (land + build)

for floors in (8, 15, 22, 30, 40, 50, 63, 75):
    print(f"{floors:3} floors   {deal(floors):6.1%}   {'#' * round(deal(floors) * 400)}")

best = max(range(1, 101), key=deal)
print(f"Best height on this lot: {best} floors, at {deal(best):.1%}")
