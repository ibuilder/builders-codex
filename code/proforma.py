# proforma.py - does this deal pencil?
land          = 2_000_000
hard_cost     = 9_000_000
soft_cost     = 1_350_000      # architect, engineers, permits, legal
contingency   = 0.10           # on hard and soft cost
rentable_sf   = 40_000
rent_per_sf   = 42.00          # a year
vacancy       = 0.07
operating_exp = 420_000        # a year
exit_cap      = 0.065          # buyer's yield when you sell
rent_growth   = 0.03
hold_years    = 5

total_cost = land + (hard_cost + soft_cost) * (1 + contingency)

def noi(year):
    """Net operating income: rent collected, minus the cost of running the building."""
    collected = rentable_sf * rent_per_sf * (1 - vacancy)
    return (collected - operating_exp) * (1 + rent_growth) ** (year - 1)

def npv(rate, flows):
    return sum(cash / (1 + rate) ** year for year, cash in enumerate(flows))

def irr(flows):
    """The yearly return at which the cash flows are worth exactly zero today."""
    low, high = -0.99, 1.0
    for _ in range(200):
        middle = (low + high) / 2
        if npv(middle, flows) > 0:
            low = middle
        else:
            high = middle
    return middle

sale = noi(hold_years + 1) / exit_cap
flows = [-total_cost] + [noi(y) for y in range(1, hold_years + 1)]
flows[-1] += sale

yield_on_cost = noi(1) / total_cost
print(f"Total cost       ${total_cost:,.0f}")
print(f"First-year NOI   ${noi(1):,.0f}")
print(f"Yield on cost    {yield_on_cost:.2%}")
print(f"Spread over cap  {(yield_on_cost - exit_cap) * 10_000:.0f} basis points")
print(f"Sale in year {hold_years}   ${sale:,.0f}")
print(f"Unlevered IRR    {irr(flows):.1%}")

print("\nWhat if rent and exit cap move?")
base_rent, base_cap = rent_per_sf, exit_cap
print("rent    " + "".join(f"{c:>8.2%}" for c in (0.060, 0.065, 0.070)))
for r in (38, 42, 46):
    row = []
    for c in (0.060, 0.065, 0.070):
        rent_per_sf = r
        f = [-total_cost] + [noi(y) for y in range(1, hold_years + 1)]
        f[-1] += noi(hold_years + 1) / c
        row.append(irr(f))
    print(f"${r:<7}" + "".join(f"{x:>8.1%}" for x in row))
