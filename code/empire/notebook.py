# notebook.py - the daily log from 1930 as a table. What did each unit cost us today?
import sqlite3
db = sqlite3.connect(":memory:")                # use "notebook.db" to keep it
db.execute("CREATE TABLE log (day, trade, floor, people, hours, done, unit, note)")
db.executemany("INSERT INTO log VALUES (?,?,?,?,?,?,?,?)", [
    ("Mon", "Brick", 12, 20, 8, 9800, "brick", ""),
    ("Tue", "Brick", 12, 20, 8, 9900, "brick", ""),
    ("Wed", "Brick", 13, 20, 8, 7100, "brick", "hoist down 2 hours"),
    ("Mon", "Drywall", 8, 10, 8, 3200, "sq ft", ""),
    ("Tue", "Drywall", 8, 10, 8, 3300, "sq ft", ""),
    ("Wed", "Drywall", 9, 10, 8, 3400, "sq ft", "")])
RATE = 95                                       # dollars an hour, a guess
for day, trade, cost, best, unit, note in db.execute("""
        SELECT day, trade, ? * people * hours / done AS cost,
               MIN(? * people * hours / done) OVER (PARTITION BY trade), unit, note
        FROM log ORDER BY trade, rowid""", (RATE * 1.0, RATE * 1.0)):
    flag = f"  <- {cost / best - 1:.0%} over our best day. {note}" if cost > best * 1.1 else ""
    print(f"{trade:8} {day}  ${cost:5.2f} a {unit}{flag}")
