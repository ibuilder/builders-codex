# crew.py - the farm tower's quietest number: how much food each worker has to move
SOLD = 16_636_000                             # pounds a year when it's full
PROFIT = 44.85                                # operating profit, millions a year
COST_PER_JOB = 58_900                         # a farm crew job, with benefits
PLAN = 317                                    # jobs on the farm company's payroll
for name, pounds_each in (("The plan", SOLD / PLAN), ("A real farm's announced rate", 19_000)):
    jobs = SOLD / pounds_each
    profit = PROFIT - (jobs - PLAN) * COST_PER_JOB / 1e6
    print(f"{name:30}{pounds_each:>8,.0f} lb a job{jobs:>7,.0f} jobs   ${profit:.0f} million a year")
