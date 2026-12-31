# restrooms.py - how many toilets, and who waits for them?
import math, random

def toilets(people):
    """Office count in the model plumbing code: 1 per 25 for the first 50, then 1 per 50."""
    return math.ceil(min(people, 50) / 25 + max(0, people - 50) / 50)

floor = 240
each_side = toilets(floor / 2)
print(f"{floor} people on a floor: {each_side} for women, {each_side} for men\n")

def average_wait(arrivals, doors):
    """Seconds people stand in line. Whoever came first takes the next free door."""
    free, waited = [0] * doors, 0
    for when, needs in arrivals:
        door = free.index(min(free))
        start = max(when, free[door])
        waited += start - when
        free[door] = start + needs
    return waited / len(arrivals)

random.seed(7)                                # same "random" people every run
def crowd(share_women, people=120, minutes=12):
    """An intermission: everybody comes at once."""
    out = []
    for _ in range(people):
        woman = random.random() < share_women
        out.append((random.uniform(0, minutes * 60), 95 if woman else 60, woman))
    return sorted(out)

print("Intermission, 120 people, 8 toilets    women    men   all 8 shared")
for share in (0.5, 0.7):
    people = crowd(share)
    w = average_wait([(t, n) for t, n, woman in people if woman], 4)
    m = average_wait([(t, n) for t, n, woman in people if not woman], 4)
    both = average_wait([(t, n) for t, n, _ in people], 8)
    print(f"  {share:.0%} women, average wait           {w:5.0f}s {m:5.0f}s {both:9.0f}s")
