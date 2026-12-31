# again.py - who would you build with again?
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE people (id INTEGER PRIMARY KEY, name, trade);
CREATE TABLE jobs   (id INTEGER PRIMARY KEY, name, year);
CREATE TABLE worked (person REFERENCES people, job REFERENCES jobs, again, why);
INSERT INTO people VALUES (1,'Rosa','Electrician'), (2,'Dev','Architect'), (3,'Tom','Ironworker'), (4,'Lena','Plumber');
INSERT INTO jobs VALUES (1,'School',2019), (2,'Clinic',2022), (3,'Tower',2025);
INSERT INTO worked VALUES (1,1,1,'told me early'), (1,2,1,'fixed it herself'), (1,3,1,'taught the kids'),
  (2,2,1,'picked up the phone'), (3,1,1,'never rushed a pick'), (3,3,1,'watched the new guy'), (4,3,0,'hid a leak');
""")
print("Call these people first:")
for name, trade, n, last, why in db.execute("""
        SELECT p.name, p.trade, COUNT(*) AS n, MAX(j.year), GROUP_CONCAT(w.why, '; ')
        FROM worked w JOIN people p ON p.id = w.person JOIN jobs j ON j.id = w.job
        GROUP BY p.id HAVING MIN(w.again) = 1 ORDER BY n DESC, MAX(j.year) DESC"""):
    print(f"  {name:5} {trade:12} {n} job{'s' if n > 1 else ' '}  last {last}  {why}")
