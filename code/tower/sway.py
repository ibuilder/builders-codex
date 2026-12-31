# sway.py - a tall building in a gusty wind, with and without a big weight hung near the top. A toy, not a design
import math, random

def ride(weight, seconds=1_200, step=0.02):
    """weight = the damper's share of the building's moving weight. Returns the typical and the worst sway, in inches."""
    random.seed(7)                                        # same storm both times, so it's a fair test
    own = 2 * math.pi / 7.0                               # the building likes to swing once every seven seconds
    best = own / (1 + weight)                             # tune the weight to nearly the same beat
    drag = math.sqrt(3 * weight / (8 * (1 + weight))) if weight else 0
    x = v = y = u = push = 0.0; seen = []                 # building, damper, wind
    for i in range(int(seconds / step)):
        if i % 50 == 0: push = random.gauss(0, 1)         # a new gust every second
        pull = weight * (best ** 2 * (y - x) + 2 * drag * best * (u - v)) if weight else 0
        v += step * (push - own ** 2 * x - 2 * 0.01 * own * v + pull)
        x += step * v
        if weight:
            u += step * (-(best ** 2) * (y - x) - 2 * drag * best * (u - v)); y += step * u
        if i * step > 200: seen.append(x)
    return math.sqrt(sum(s * s for s in seen) / len(seen)), max(map(abs, seen))

bare = ride(0)
for name, share in [("No damper", 0), ("Half a percent", 0.005), ("One percent", 0.01), ("Two percent", 0.02)]:
    usual, worst = ride(share)
    print(f"{name:15} usual sway {usual / bare[0]:4.0%}  worst {worst / bare[1]:4.0%}  {'#' * round(usual / bare[0] * 30)}")
