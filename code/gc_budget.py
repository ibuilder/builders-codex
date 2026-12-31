# gc_budget.py - general conditions and requirements, month by month
MONTHS = 18

# General conditions: the people who run the job. (role, $ a month, from, to, share of time)
staff = [
    ("Project executive",      32000, 1, 18, 0.20),
    ("Project manager",        22000, 1, 18, 1.00),
    ("Superintendent",         23000, 1, 18, 1.00),
    ("Assistant super",        16000, 4, 17, 1.00),
    ("Project engineer",       13000, 1, 18, 1.00),
    ("Safety manager",         17000, 3, 16, 0.50),
    ("Project accountant",     12000, 1, 18, 0.25),
]
# General requirements that cost money every month. (item, $ a month, from, to)
monthly = [
    ("Trailers, power, internet",   6500, 1, 18), ("Fence, gates, signs",  1800, 1, 18),
    ("Toilets and wash stations",   2400, 1, 18), ("Dumpsters and cleanup", 9500, 3, 18),
    ("Hoist with operator",        38000, 6, 15), ("Temporary heat",       21000, 9, 12),
    ("Site security",               7000, 6, 18), ("Software",              3500, 1, 18),
]
# General requirements you pay for once. (item, $, month)
once = [("Permits and fees", 85000, 1), ("Set up the site", 60000, 1), ("Survey and layout", 45000, 2),
        ("Mock-ups and testing", 55000, 5), ("Final cleaning", 48000, 17), ("Demobilize", 30000, 18)]

def month_cost(m):
    people = sum(pay * share for _, pay, a, b, share in staff if a <= m <= b)
    things = sum(cost for _, cost, a, b in monthly if a <= m <= b)
    return people, things, sum(cost for _, cost, when in once if when == m)

table = [month_cost(m) for m in range(1, MONTHS + 1)]
conditions = sum(row[0] for row in table)
requirements = sum(row[1] + row[2] for row in table)
print(f"General conditions (people)    ${conditions:>10,.0f}")
print(f"General requirements (things)  ${requirements:>10,.0f}")
print(f"Together, on a $40M job        {(conditions + requirements) / 40e6:.1%}")

last = table[-1]
print(f"\nEvery extra month at the end   ${last[0] + last[1]:>10,.0f}")
busy = table[10]
print(f"Every month lost in the middle ${busy[0] + busy[1]:>10,.0f}   (hoist and heat are still here)")
