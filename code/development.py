# development.py - a ground-up deal, tested against the stock market
HURDLE = 0.08

land        = 12_000_000
hard        = 62_000_000
soft        = 14_000_000
contingency = 0.05 * hard + 0.05 * soft
carry       = 5_500_000             # loan interest and fees while you build
total_cost  = land + hard + soft + contingency + carry

# Where the money comes from
senior_loan = 0.55 * total_cost
eb5_investors, eb5_each = 16, 937_500
eb5_loan    = eb5_investors * eb5_each
equity      = total_cost - senior_loan - eb5_loan

senior_rate, eb5_rate = 0.065, 0.05   # interest only, to keep it simple

# What it earns
noi_first, growth = 7_600_000, 0.03
exit_cap, sale_cost = 0.0575, 0.02
build_share = [0.30, 0.40, 0.30]      # three years of spending
lease_up    = 0.50                    # half a year's income in the first open year
open_years  = 6

def irr(flows):
    low, high = -0.99, 1.0
    for _ in range(200):
        mid = (low + high) / 2
        value = sum(f / (1 + mid) ** y for y, f in enumerate(flows))
        low, high = (mid, high) if value > 0 else (low, mid)
    return mid

def cash_flows(cost=total_cost, noi=noi_first, cap=exit_cap):
    income = [noi * (1 + growth) ** y * (lease_up if y == 0 else 1) for y in range(open_years)]
    sale = noi * (1 + growth) ** open_years / cap * (1 - sale_cost)
    whole = [-cost * s for s in build_share] + income
    whole[-1] += sale
    # Equity goes in first, then the loans finish the building.
    own = equity + (cost - total_cost)
    owner = [-own * 0.70, -own * 0.30, 0]
    interest = senior_loan * senior_rate + eb5_loan * eb5_rate
    owner += [i - interest for i in income]
    owner[-1] += sale - senior_loan - eb5_loan
    return whole, owner

def deal(**change):
    whole, owner = cash_flows(**change)
    return irr(whole), irr(owner)

def deal_flows(**change):
    return cash_flows(**change)[1]

if __name__ == "__main__":
    whole, owner = deal()
    for label, value in [("Land", land), ("Hard cost", hard), ("Soft cost", soft),
                         ("Contingency", contingency), ("Interest and fees", carry),
                         ("TOTAL", total_cost), ("Senior loan", senior_loan),
                         ("EB-5 loan", eb5_loan), ("Equity", equity)]:
        print(f"{label:18} ${value:>12,.0f}   {value / total_cost:6.1%}")
    print(f"\nYield on cost {noi_first / total_cost:.2%}, against a {exit_cap:.2%} exit cap")
    print(f"EB-5 jobs to create: at least {eb5_investors * 10}\n")
    tests = {"Base case": {}, "Costs 10% more": {"cost": total_cost * 1.10},
             "Income 10% less": {"noi": noi_first * 0.90},
             "Exit cap up half a point": {"cap": exit_cap + 0.005},
             "All three at once": {"cost": total_cost * 1.10, "noi": noi_first * 0.90, "cap": exit_cap + 0.005}}
    for name, change in tests.items():
        whole, owner = deal(**change)
        verdict = "clears" if whole > HURDLE else "FAILS"
        print(f"{name:26} project {whole:5.1%}   owner {owner:5.1%}   {verdict} the {HURDLE:.0%} test")
