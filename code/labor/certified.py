# certified.py - check this week's payroll against the wage sheet before anybody signs it. Made-up rates
SHEET = {"Electrician": (52.00, 31.50), "Laborer": (34.00, 22.00)}     # basic rate, fringe, dollars an hour
APPRENTICE = {"Electrician": 0.60}                                     # share of the basic rate, from the program's papers
week = [dict(who="Ana", does="Electrician", hours=44, rate=52.00, plan=20.00, cash=11.50),
        dict(who="Ben", does="Laborer", hours=40, rate=34.00, plan=18.00, cash=0),
        dict(who="Cal", does="Laborer", hours=46, rate=56.00, plan=0, cash=0),
        dict(who="Dee", does="Electrician", hours=40, rate=31.20, plan=20.00, cash=11.50, apprentice=True, papers=False)]
for p in week:
    basic, fringe = SHEET[p["does"]]
    if p.get("apprentice") and p["papers"]:
        basic *= APPRENTICE[p["does"]]
    over = max(0, p["hours"] - 40)
    owed = p["hours"] * (basic + fringe) + over * basic / 2            # fringe on every hour, the extra half on basic only
    paid = p["hours"] * (p["rate"] + p["plan"] + p["cash"]) + over * SHEET[p["does"]][0] / 2
    short = owed - paid
    why = "" if short < 0.01 else "  no papers, so she's owed the full rate" if p.get("apprentice") else "  the benefits don't add up to the fringe"
    print(f"{p['who']:5}{p['does']:13}{p['hours']} h  owed ${owed:8,.2f}  paid ${paid:8,.2f}  " + ("ok" if short < 0.01 else f"SHORT ${short:,.2f}") + why)
