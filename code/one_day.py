# one_day.py - what each kind of building wants from its systems (rules of thumb, not a design)
kinds = {          # sq ft a person, sq ft a ton, gallons a person a day, watts a sq ft, hours a day
    "Apartments": (400, 500, 60, 3, 24), "Office": (200, 400, 13, 6, 11), "Retail": (60, 300, 3, 8, 12),
    "Warehouse": (2000, 1200, 13, 2, 16), "Hotel": (300, 400, 80, 5, 24), "Hospital": (150, 250, 120, 12, 24),
}
AREA = 100_000
print(f"100,000 square feet{'people':>9}{'tons':>7}{'gallons':>10}{'kilowatts':>11}{'hours':>7}")
for kind, (per_person, per_ton, gallons, watts, hours) in kinds.items():
    people = AREA / per_person
    print(f"{kind:19}{people:>9,.0f}{AREA / per_ton:>7,.0f}{people * gallons:>10,.0f}{AREA * watts / 1000:>11,.0f}{hours:>7}")
