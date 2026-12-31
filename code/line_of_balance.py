# line_of_balance.py - keep the trades from running into each other
FLOORS = 12
BUFFER = 2                                     # empty days between trades on a floor

def plan(trades):
    """trades: [(name, days per floor)]. Returns start days with no crossings."""
    starts, rows = [], []
    for i, (name, pace) in enumerate(trades):
        start, tightest = 0, None
        if i:
            before_start, before_pace = starts[i - 1], trades[i - 1][1]
            for floor in range(FLOORS):        # check EVERY floor, not just the first
                clear = before_start + (floor + 1) * before_pace + BUFFER
                need = clear - floor * pace
                if need > start:
                    start, tightest = need, floor + 1
        starts.append(start)
        rows.append((name, pace, start, start + FLOORS * pace, tightest))
    return rows

def crash(trades):
    """What a careless bar chart does: start each trade when floor 1 is free."""
    start = 0
    for (a, pace_a), (b, pace_b) in zip(trades, trades[1:]):
        start_b = start + pace_a + BUFFER
        for floor in range(FLOORS):
            if start_b + floor * pace_b < start + (floor + 1) * pace_a:
                print(f"  {b} runs into {a} on floor {floor + 1}")
                break
        start = start_b

def show(title, trades):
    rows = plan(trades)
    print(title)
    for name, pace, start, end, tightest in rows:
        where = f"   tightest at floor {tightest}" if tightest else ""
        print(f"  {name:10} {pace} days a floor   day {start:3} to {end:3}{where}")
    print(f"  Last trade leaves on day {rows[-1][3]}\n")

as_bid = [("Rough-in", 5), ("Framing", 3), ("Drywall", 4), ("Finishes", 5)]
matched = [("Rough-in", 4), ("Framing", 4), ("Drywall", 4), ("Finishes", 4)]

if __name__ == "__main__":
    print("If everyone starts as soon as floor 1 is free:")
    crash(as_bid)
    print()
    show("Each crew at its own speed, never crossing:", as_bid)
    show("Every crew matched to 4 days a floor:", matched)
