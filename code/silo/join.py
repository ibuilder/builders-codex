# join.py - three departments, one answer
import csv
import sqlite3

db = sqlite3.connect(":memory:")
for name in ("budget", "rfis", "schedule"):
    with open(f"{name}.csv", newline="") as f:
        rows = list(csv.reader(f))
    columns = ", ".join(rows[0])
    blanks = ", ".join("?" * len(rows[0]))
    db.execute(f"CREATE TABLE {name} ({columns})")
    db.executemany(f"INSERT INTO {name} VALUES ({blanks})", rows[1:])

question = """
    SELECT b.code,
           b.forecast - b.budget              AS over_budget,
           (SELECT COUNT(*) FROM rfis r
             WHERE r.code = b.code AND r.days_open + 0 > 14) AS late_rfis,
           MIN(s.float_days + 0)              AS worst_float
      FROM budget b LEFT JOIN schedule s ON s.code = b.code
     GROUP BY b.code
     ORDER BY over_budget DESC
"""
print("code      over budget   late RFIs   worst float")
for code, over, late, worst in db.execute(question):
    warning = "  <-- same problem, three departments" if over > 0 and late and worst < 0 else ""
    print(f"{code:8} {over:>12,} {late:>11} {worst:>13}{warning}")
