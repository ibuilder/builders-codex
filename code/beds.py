# beds.py - what does a bed have to earn? (example numbers)
beds, full, days = 56, 0.90, 365
paid_per_day = 243                      # what public payers are assumed to cover
running_costs = 5_400_000               # a year: staff, food, power, repairs
loan_payment = 320_000
nights = beds * full * days
need = (running_costs + loan_payment) / nights
print(f"{nights:,.0f} nights of care a year")
print(f"Each night must bring in ${need:,.0f}. Payers cover ${paid_per_day}.")
print(f"Someone else has to give ${(need - paid_per_day) * nights:,.0f} every year.")
for share in (0.70, 0.80, 0.90, 1.00):
    print(f"  {share:.0%} full: ${(running_costs + loan_payment) / (beds * share * days):,.0f} a night")
