# next_buyer.py - your exit price has to work for the next person's bank (made-up numbers)
def payment(loan, rate, years):                 # one year of loan payments
    r, n = rate / 12, years * 12
    return loan * r / (1 - (1 + r) ** -n) * 12
noi, cap = 3_000_000, 0.055                     # income that year, and your hoped-for cap rate
rate, years, cover, debt_yield, down = 0.0675, 30, 1.25, 0.09, 0.35
hoped = noi / cap
by_cover = noi / cover / payment(1, rate, years)
by_yield = noi / debt_yield
loan = min(by_cover, by_yield)
print(f"Your price at a {cap:.2%} cap      ${hoped:12,.0f}")
print(f"Loan if income must cover {cover}x ${by_cover:12,.0f}")
print(f"Loan at a {debt_yield:.0%} debt yield       ${by_yield:12,.0f}")
print(f"A buyer with {down:.0%} down can pay  ${loan / (1 - down):12,.0f}, a {noi / (loan / (1 - down)):.2%} cap")
print(f"At your price they need {1 - loan / hoped:.0%} down")
