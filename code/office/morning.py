# morning.py - the five-minute brief: what a superintendent needs to know before the gate opens
import pathlib, sqlite3, sys
from datetime import date, timedelta
HERE = pathlib.Path(__file__).parent
TODAY = date(2027, 3, 2)                       # change to date.today() on a real job
FORECAST = {"wind_mph": 28, "low_f": 36, "rain": False}                 # type it in, or have a program fetch it

db = sqlite3.connect(":memory:")
db.executescript((HERE / "jobsite.sql").read_text())
db.executemany("INSERT INTO companies VALUES (?,?,?,?,?)", [(1, "Bay Mechanical", "Duct", "Ruiz", "2027-03-20"),
    (2, "Lee Electric", "Electrical", "Lee", "2027-12-31"), (3, "North Concrete", "Concrete", "Okafor", "2027-03-01")])
db.executemany("INSERT INTO areas VALUES (?,?)", [(1, "Level 3 east"), (2, "Level 4"), (3, "Roof")])
db.executemany("INSERT INTO tasks VALUES (?,?,?,?,?,?,?,?)", [(1, "Hang duct", 1, 1, "2027-03-01", "2027-03-05", 6, 0),
    (2, "Pull feeders", 2, 1, "2027-03-02", "2027-03-04", 4, 0), (3, "Pour curbs", 3, 3, "2027-03-02", "2027-03-02", 8, 0),
    (4, "Set panels", 2, 2, "2027-03-04", "2027-03-08", 3, 0)])
db.execute("INSERT INTO rfis VALUES (41, 'Panel location conflicts with duct', 4, '2027-03-03', NULL)")
db.executemany("INSERT INTO deliveries VALUES (?,?,?,?,?,?)", [(1, "Duct, 2 trucks", 1, "2027-03-02", "07:00", "North"), (2, "Curb concrete, 9 yards", 3, "2027-03-02", "07:30", "North")])
db.execute("INSERT INTO inspections VALUES (1, 'Electrical rough-in', 1, '2027-03-03', NULL)")

today, soon = str(TODAY), str(TODAY + timedelta(days=3))
ask = lambda sql, *blanks: db.execute(sql, blanks).fetchall()
print(f"{TODAY:%A, %B %d}\n")
working = ask("SELECT t.name, a.name, c.name, c.foreman, t.people, c.insured_until FROM tasks t JOIN areas a ON a.id = t.area JOIN companies c ON c.id = t.company WHERE t.start <= ? AND t.finish >= ? AND done = 0", today, today)
print(f"WORKING: {sum(w[4] for w in working)} people")
for task, area, firm, foreman, people, _ in working:
    print(f"  {task}, {area}: {firm}, {people} people, ask for {foreman}")
print("STOP AND LOOK")
for _, _, firm, _, _, until in working:
    if until < today: print(f"  {firm}'s insurance ran out on {until}. Nobody works until it's fixed")
    elif until < str(TODAY + timedelta(days=30)): print(f"  {firm}'s insurance runs out on {until}. Ask today")
if FORECAST["low_f"] <= 40 and any("Pour" in w[0] for w in working): print(f"  Low of {FORECAST['low_f']} and a pour. Use the cold weather plan")
if FORECAST["wind_mph"] >= 25: print(f"  Wind to {FORECAST['wind_mph']} mph. Check the crane's limit and tie down the roof")
for hour, n in ask("SELECT gate || ' gate, ' || min(hour) || ' to ' || max(hour), count(*) FROM deliveries WHERE day = ? GROUP BY gate HAVING count(*) > 1 AND max(hour) < time(min(hour), '+1 hour')", today):
    print(f"  {n} deliveries at once: {hour}")
print("COMING")
for task, area, foreman, rfi, question, start in ask("SELECT * FROM blocked WHERE start <= ?", soon):
    print(f"  {task}, {area}, starts {start} and RFI {rfi} is still open: {question}")
for what, area, day in ask("SELECT what, a.name, day FROM inspections i JOIN areas a ON a.id = i.area WHERE passed IS NULL AND day BETWEEN ? AND ?", today, soon):
    print(f"  Inspection {day}: {what}, {area}. Walk it today")
