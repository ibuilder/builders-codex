# daily.py - are we winning?
plan_per_day = {"Steel (tons)": 40, "Deck (sq ft)": 6000, "Curtain wall (panels)": 18}

done = {
    "Steel (tons)":          [42, 38, 44, 41, 39],
    "Deck (sq ft)":          [6100, 5200, 4800, 4500, 4100],
    "Curtain wall (panels)": [18, 19, 17, 20, 18],
}

for work, days in done.items():
    average = sum(days) / len(days)
    behind = plan_per_day[work] * len(days) - sum(days)
    falling = all(b < a for a, b in zip(days[1:], days[2:]))
    note = "falling every day, go look" if falling and behind > 0 else "on plan" if behind <= 0 else "behind"
    print(f"{work:22} {average:8,.0f} a day   {note}")
