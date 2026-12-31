# twice.py - the deal needs this much of your money. How much should you be able to reach?
COST, LOAN, HARD, RATE = 44_000_000, 29_000_000, 30_000_000, 0.065          # made up
equity = COST - LOAN
trouble = {
    "Hard cost runs 10% over": HARD * 0.10,
    "Nine months late, interest running": LOAN * RATE * 9 / 12,
    "Slow lease-up, building half empty": 1_600_000,
    "New loan comes in 20% short": LOAN * 0.20}
print(f"{'Your money in the budget':36} ${equity:>12,.0f}")
total = equity
for name, more in trouble.items():
    total += more
    print(f"{name:36} ${more:>12,.0f}   running total ${total:>12,.0f}")
print(f"On a very bad day you need {total / equity:.1f} times what the budget said")
