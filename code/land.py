# land.py - what can you afford to pay for the dirt? Work backward from the finished building
YEARLY_INCOME = 4_200_000                     # rent left after running the building
WANT = 0.075                                  # income divided by total cost. The least you'll accept
HARD, SOFT, MONEY = 34_000_000, 8_500_000, 3_600_000                    # build it, plan it, borrow for it
most_total = YEARLY_INCOME / WANT
for name, income, cost in (("As planned", 1.00, 1.00), ("Rents 5% lower", 0.95, 1.00), ("Hard cost 10% higher", 1.00, 1.10), ("Both", 0.95, 1.10)):
    land = YEARLY_INCOME * income / WANT - HARD * cost - SOFT - MONEY
    print(f"{name:22} most you can pay for the land: ${land / 1e6:5.1f} million")
