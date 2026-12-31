# shrink.py - the design contingency should turn into real things as the drawings fill in. Made up, in millions
TARGET = 40.0
looks = [  # drawings, what we can count, price rises before we buy, design contingency, as a share
    ("Schematic",          35.2, 0.8, 0.10),
    ("Design development", 37.1, 0.7, 0.05),
    ("Construction docs",  39.8, 0.4, 0.00),
]
for name, counted, rises, share in looks:
    unknown = counted * share
    total   = counted + rises + unknown
    word    = "ok" if total <= TARGET else f"OVER by {total - TARGET:.1f}. Fix it now, on paper"
    print(f"{name:<20} counted {counted:.1f} + not drawn yet {unknown:.1f} + prices {rises:.1f} = {total:.1f}  {word}")
