# gaps.py - what does the job need that nobody bought, and what did two people buy?
needed = {"firestopping", "access doors", "fire alarm", "pipe painting", "roof patching"}

bought = {
    "Sprinkler": {"firestopping", "access doors"},
    "Electrical": {"fire alarm", "access doors"},
    "Roofing": {"roof patching"},
}

for item in sorted(needed):
    who = [trade for trade, items in bought.items() if item in items]
    if not who:
        print(f"GAP      {item}")
    elif len(who) > 1:
        print(f"DOUBLE   {item}: {', '.join(who)}")
