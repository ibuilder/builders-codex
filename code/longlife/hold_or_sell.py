# hold_or_sell.py - sell today, or hold it a while? Millions of dollars, made-up building
NOI, GROWS, CAP, LOAN, PAYMENT = 3.0, 0.03, 0.06, 28.0, 2.1      # the payment is a year of principal and interest
SELLING, PAID_DOWN = 0.02, 0.5                                 # cost of a sale, and loan paid off each year
def pocket(year):                                              # what's left if you sell at the end of that year
    return NOI * (1 + GROWS) ** year / CAP * (1 - SELLING) - (LOAN - PAID_DOWN * year)
def yearly_return(flows):                                      # the rate that makes the flows add to zero
    low, high = -0.9, 1.0
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (mid, high) if sum(f / (1 + mid) ** t for t, f in enumerate(flows)) > 0 else (low, mid)
    return mid
today = pocket(0)
print(f"Sell today and walk away with ${today:.1f} million")
for years, big_check in ((5, 0), (5, 6), (10, 6)):
    flows = [-today] + [NOI * (1 + GROWS) ** y - PAYMENT for y in range(years)]
    flows[2] -= big_check                                      # a new roof and elevators in year 2
    flows[years] += pocket(years)
    print(f"Hold {years:2} years, big check ${big_check} million: {yearly_return(flows):.1%} a year on that money")
