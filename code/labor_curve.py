# labor_curve.py - how many people, when, and what that does to the job
import math
HOURS = 210_000                     # field hours in the estimate, all trades
MONTHS = 18
HOURS_PER_PERSON = 160              # in a month
RATE = 95                           # dollars an hour, with burden
PEAK_AT = 0.55                      # the hump lands a little past the middle

def bell(months, peak_at=PEAK_AT, width=0.22):
    """Share of the work done in each month. Adds up to 1."""
    raw = [math.exp(-(((m - 0.5) / months - peak_at) / width) ** 2 / 2) for m in range(1, months + 1)]
    return [r / sum(raw) for r in raw]

def forecast(months):
    return [HOURS * share / HOURS_PER_PERSON for share in bell(months)]

crew = forecast(MONTHS)
total = 0
print("Month  People  Spent so far")
for m, people in enumerate(crew, start=1):
    total += people * HOURS_PER_PERSON * RATE
    print(f"{m:5}  {people:6.0f}  ${total / 1e6:5.1f}M  {'#' * round(people / 3)}")

average = sum(crew) / MONTHS
print(f"\nAverage {average:.0f} people. Peak {max(crew):.0f}, in month {crew.index(max(crew)) + 1}.")
print(f"Plan toilets, hoist, parking and foremen for {max(crew):.0f}, not {average:.0f}.")

squeezed = forecast(15)
print(f"\nSame work in 15 months: peak {max(squeezed):.0f}, "
      f"{max(squeezed) / max(crew) - 1:.0%} more people in the same building.")

# Six months in: what do the real hours say?
planned = sum(crew[:6]) * HOURS_PER_PERSON
actual, percent_done = 52_000, 0.19
print(f"\nMonth 6: planned {planned:,.0f} hours, used {actual:,}, and {percent_done:.0%} of the work is in.")
print(f"At this pace the job takes {actual / percent_done:,.0f} hours, not {HOURS:,}.")
