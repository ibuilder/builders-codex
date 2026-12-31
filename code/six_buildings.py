# six_buildings.py - six kinds of real estate, six ways to get to one number
# All figures are made-up examples. NOI is what's left after running the building.

def apartments():
    rent   = 200 * 2_900 * 12                 # units x rent x months
    vacant = rent * 0.05
    other  = 200 * 140 * 12                   # parking, storage, pets
    income = rent - vacant + other
    running = 200 * 7_200                     # staff, repairs, insurance, power for the halls
    taxes   = income * 0.12
    reserve = 200 * 300                       # roofs and fridges wear out
    return income, income - running - taxes - reserve, 62_000_000, 0.0525

def office():
    area   = 200_000
    rent   = area * 44 * (1 - 0.14)           # dollars a square foot a year, 14% empty
    extras = area * 3 * (1 - 0.14)            # tenants pay cost increases over a base year
    income = rent + extras
    running = area * 16                       # we clean it, cool it and pay the taxes
    # Every lease that ends costs money: new walls and a broker
    turning_over = area / 10                  # a tenth of the leases end each year
    new_tenants  = turning_over * (0.4 * 90 + 0.4 * 26 + 0.6 * 30 + 0.6 * 12)
    return income, income - running - new_tenants, 82_000_000, 0.075

def retail():
    area = 100_000
    rent = area * 32 * (1 - 0.07)
    paid_back = area * 11 * (1 - 0.07)        # tenants repay taxes, insurance, upkeep
    # Percentage rent: one store pays 6% of its sales above a line
    sales, line = 9_500_000, 8_000_000
    bonus = max(0, sales - line) * 0.06
    income = rent + paid_back + bonus
    return income, income - area * 11 - area * 1.5, 40_000_000, 0.07

def warehouse():
    area = 400_000
    rent = area * 9.50 * (1 - 0.05)
    paid_back = area * 2.60 * (1 - 0.05)
    income = rent + paid_back
    return income, income - area * 2.60 - area * 0.35, 52_000_000, 0.06

def hotel():
    rooms, rate, full = 180, 215, 0.72
    room_sales = rooms * 365 * full * rate
    food, other = room_sales * 0.22, room_sales * 0.05
    income = room_sales + food + other
    departments = room_sales * 0.27 + food * 0.72 + other * 0.45
    everybody   = income * 0.27               # office, sales, repairs, power
    gross       = income - departments - everybody          # gross operating profit
    manager     = income * 0.03
    fixed       = income * 0.06               # property tax and insurance
    furniture   = income * 0.04               # beds and carpet, saved every year
    return income, gross - manager - fixed - furniture, 49_000_000, 0.08

print(f"{'':11}{'income':>13}{'kept (NOI)':>13}{'kept':>7}{'yield':>8}{'worth':>14}{'gain':>14}")
for kind in (apartments, office, retail, warehouse, hotel):
    income, noi, cost, cap = kind()
    worth = noi / cap
    print(f"{kind.__name__:11}{income:>13,.0f}{noi:>13,.0f}{noi / income:>7.0%}{noi / cost:>8.1%}"
          f"{worth:>14,.0f}{worth - cost:>14,.0f}")

# Condos have no NOI. You sell them once and you're done.
sales = 90 * 1_050 * 1_150                    # units x square feet x price
selling = sales * 0.06
cost = 91_000_000                             # land, building, loan interest
profit = sales - selling - cost
print(f"\ncondos      sales {sales:,.0f}, profit {profit:,.0f}, {profit / cost:.1%} on cost, once")
