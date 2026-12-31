# soft_first.py - what have we spent by each gate, and how well do we know the big number? Chapter 14's tower, in millions
HARD = 62.0
soft = {                       # total, then the share gone by the end of SD, DD, CDs and the first shovel. Made up
    "Architect and engineers":   (5.0, .10, .35, .75, .80),
    "Developer's own team":      (1.5, .10, .20, .35, .40),
    "Survey, borings, testing":  (0.6, .40, .50, .55, .60),
    "Legal and title":           (1.0, .15, .25, .40, .90),
    "Permits and city fees":     (1.2, .00, .05, .40, .90),
    "Insurance":                 (1.6, .00, .00, .00, .50),
    "Taxes while we build":      (1.1, .05, .10, .20, .25),
    "Marketing and leasing":     (2.0, .00, .05, .10, .15),
}
gates = [("End of SD", -.20, .30), ("End of DD", -.15, .20), ("100% CDs", -.05, .10), ("First shovel", 0, 0)]
print("Gate           Soft cost spent    Hard cost could be")
for i, (gate, low, high) in enumerate(gates, 1):
    spent = sum(row[0] * row[i] for row in soft.values())
    span = f"{HARD * (1 + low):.0f} to {HARD * (1 + high):.0f}" if high else f"{HARD:.0f}, signed"
    print(f"{gate:14} {spent:5.1f}  ({spent / 14:3.0%})        {span}")
