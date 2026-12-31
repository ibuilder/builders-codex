# nobody_home.py - nobody can go in and fix it. How good does each rack have to be?
from math import comb

RACKS, SPARE, YEARS = 16, 2, 5         # we can lose 2 of 16 and still do the job

def still_working(yearly_failure):
    """The chance that no more than SPARE racks have died by the end."""
    dead = 1 - (1 - yearly_failure) ** YEARS
    return sum(comb(RACKS, n) * dead ** n * (1 - dead) ** (RACKS - n) for n in range(SPARE + 1))

print("A rack's chance of dying each year   Chance the pod makes it five years")
for rate in (0.005, 0.01, 0.015, 0.03, 0.05, 0.08):
    odds = still_working(rate)
    print(f"{rate:20.1%} {odds:32.0%}   {'good enough' if odds >= 0.89 else 'no'}")
