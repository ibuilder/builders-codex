# stone_by_stone.py - build a cathedral with no loan: lay stone only as fast as money comes
PHASES = {"Foundations": 14.6, "Choir and apse": 61.2, "Crossing and transepts": 40.8, "Nave, east half": 24.9,
          "Nave, west half": 21.8, "West front and towers": 32.5, "Tower and spire": 14.1, "Glass, floors, organ": 52.9}
MASONS = 24.0                                 # most work the crews can place in a year, in millions
GIVING_GROWS, COSTS_GROW = 1.03, 1.035        # costs climb a little faster than gifts

def build(families, monthly=10, big_gifts=3.0):
    total, bank, done, year, finished = sum(PHASES.values()), 0.0, 0.0, 2026, {}
    while done < total - 0.001 and year < 2226:
        year += 1
        t = year - 2026
        gifts = families * monthly * 12 / 1e6 + 2500 * 9.43 * 52 * 0.25 / 1e6 + big_gifts + 1.2   # bequests are the 1.2
        visitors = 0.54 if year >= 2030 else 0
        bank += (gifts + visitors) * GIVING_GROWS ** t
        work = min(MASONS, total - done, bank / COSTS_GROW ** t)      # the money, the crew or the job runs out
        bank -= work * COSTS_GROW ** t
        done += work
        mark = 0
        for name, cost in PHASES.items():
            mark += cost
            if done >= mark - 0.001:
                finished.setdefault(name, year)
    return finished

for name, year in build(45_000).items():
    print(f"  {name:24} done in {year}")
print()
for label, args in {"Base plan, 45,000 families": (45_000,), "Half as many families": (22_500,),
                    "Twice as many families": (90_000,), "One $100 million donor": (45_000, 10, 13.0)}.items():
    print(f"{label:28} finished in {build(*args).get('Glass, floors, organ', 'never')}")
