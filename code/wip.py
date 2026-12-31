# wip.py - are our jobs making money, or are we living on the next owner's cash?
jobs = [  # name, contract, cost we expect at the end, cost so far, billed so far
    ("School",    12_000_000, 11_040_000, 6_624_000, 7_900_000),
    ("Clinic",     8_000_000,  7_440_000, 5_580_000, 5_600_000),
    ("Warehouse", 20_000_000, 18_600_000, 1_860_000, 3_500_000),
    ("Hotel",     15_000_000, 15_600_000, 7_800_000, 8_000_000),
]
print(f"{'':11}{'done':>5}{'earned':>12}{'billed':>12}{'over/(under)':>14}{'profit so far':>15}")
over = under = total = 0
for name, contract, final_cost, cost, billed in jobs:
    done = cost / final_cost
    earned = contract * done                  # income is what we've built, not what we've billed
    profit = earned - cost
    if final_cost > contract:                 # a loss is booked in full the day you see it
        profit = contract - final_cost
    gap = billed - earned
    over, under, total = over + max(0, gap), under + max(0, -gap), total + profit
    print(f"{name:11}{done:5.0%}{earned:12,.0f}{billed:12,.0f}{gap:14,.0f}{profit:15,.0f}")
print(f"\nProfit so far         ${total:>10,.0f}")
print(f"Billed ahead          ${over:>10,.0f}   a debt: we owe that work")
print(f"Built and not billed  ${under:>10,.0f}   our cash, sitting in their building")
