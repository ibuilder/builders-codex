# trimesters.py - a crew-loaded linear schedule for a 20-story job, nine months, made-up numbers
FLOORS, DUE = 20, 195                           # 39 weeks of five days
FOUNDATION = (65, 30)                           # days, people
TEST = (20, 12)                                 # fire alarm, elevators, inspections
trades = [("Structure", 40, 0), ("Risers and shafts", 24, 5), ("Skin", 18, 5), ("Rough-in", 45, 8),
          ("Walls and board", 40, 12), ("Finishes", 45, 10), ("Doors and fixtures", 25, 5)]   # people, days behind

def plan(days_a_floor):                         # every trade climbs at the same speed
    start, rows = FOUNDATION[0], []
    for name, people, behind in trades:
        start += behind                         # follow the crew ahead, never on top of it
        rows.append((name, people, start, start + FLOORS * days_a_floor))
    return rows, rows[-1][3] + TEST[0]

def people_on(day, rows, done):
    n = FOUNDATION[1] if day < FOUNDATION[0] else 0
    n += sum(p for _, p, a, b in rows if a <= day < b)
    return n + (TEST[1] if done - TEST[0] <= day < done else 0)

rows, done = plan(3)
print("Trade               crew   floor 1   floor 20 done")
for name, people, a, b in rows:
    print(f"{name:18} {people:5}   day {a + 1:3}   day {b:3}")
print(f"Tested and ready on day {done}. Due on day {DUE}. {DUE - done} days to spare.\n")
print("Month  people at mid-month")
for month in range(9):
    day = int((month + 0.5) * DUE / 9)
    n = people_on(day, rows, done)
    print(f"  {month + 1}   {n:4}  {'#' * (n // 6)}{'   trimester ' + str(month // 3 + 1) if month % 3 == 0 else ''}")
late = plan(4)[1]
print(f"\nOne more day on every floor: ready on day {late}, {late - DUE} days late.")
