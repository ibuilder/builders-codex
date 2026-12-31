# footing.py - same column, different dirt. How big does the foot have to be?
import math
LOAD = 600_000                                   # pounds coming down one column. Made up
HOLDS = {"Crystalline bedrock": 12_000, "Sedimentary rock": 4_000, "Sandy gravel": 3_000,
         "Sand": 2_000, "Clay": 1_500}           # pounds on each square foot, from the code's starting table
BAY = 25 * 25                                    # square feet of floor around each column

for ground, pounds in HOLDS.items():
    area = LOAD / pounds
    share = area / BAY
    advice = "spread footing" if share < 0.4 else "footings nearly touch. Price a mat or piles"
    print(f"{ground:20} {math.sqrt(area):5.1f} ft square  {share:4.0%} of the bay   {advice}")
