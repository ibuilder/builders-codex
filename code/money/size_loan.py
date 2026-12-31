# size_loan.py - how much will the bank lend? Four tests, and the smallest answer wins
def yearly_payment(loan, rate, years=30):
    r, n = rate / 12, years * 12
    return loan * r / (1 - (1 + r) ** -n) * 12

VALUE, COST, NOI, RATE = 48_000_000, 44_000_000, 2_750_000, 0.065          # made up
LTV, LTC, COVER, DEBT_YIELD = 0.65, 0.70, 1.25, 0.09                       # each lender picks its own

tests = {
    f"{LTV:.0%} of the finished value": VALUE * LTV,
    f"{LTC:.0%} of what it costs": COST * LTC,
    f"Income covers it {COVER} times": NOI / COVER / yearly_payment(1, RATE),
    f"Income is {DEBT_YIELD:.0%} of the loan": NOI / DEBT_YIELD}
loan = min(tests.values())
for name, most in tests.items():
    print(f"{name:32} ${most:>12,.0f}{'   <- this one' if most == loan else ''}")
print(f"{'You bring':32} ${COST - loan:>12,.0f}   {(COST - loan) / COST:.0%} of the cost")
