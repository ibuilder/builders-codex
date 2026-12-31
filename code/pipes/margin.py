# margin.py - why "it's exactly strong enough" fails half the time. A picture of the idea, not a design
from statistics import NormalDist
LOAD_VARIES, STRENGTH_VARIES = 0.15, 0.10       # loads wander about 15%, strength about 10%. Made up, but not silly
print("Strong enough for   Fails, out of a million")
for factor in (1.0, 1.25, 1.5, 1.67, 2.0, 3.0):
    left_over = NormalDist(factor, factor * STRENGTH_VARIES) - NormalDist(1, LOAD_VARIES)     # strength minus load
    print(f"{factor:5.2f} times the load {left_over.cdf(0) * 1e6:14,.0f}")
