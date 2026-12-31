# punch.py - the foundation and the frame: one table, and the rules for moving an item
import sqlite3
MOVES = {("open", "fixed"): "ready", ("ready", "good"): "closed", ("ready", "not yet"): "open"}

def connect(file="punch.db"):
    db = sqlite3.connect(file)
    db.row_factory = sqlite3.Row
    db.execute("""CREATE TABLE IF NOT EXISTS item (id INTEGER PRIMARY KEY, room TEXT NOT NULL, trade TEXT NOT NULL,
                  what TEXT NOT NULL, state TEXT NOT NULL DEFAULT 'open', fixed_by TEXT DEFAULT '')""")
    db.execute("CREATE TABLE IF NOT EXISTS log (item INTEGER, who TEXT, did TEXT, at TEXT DEFAULT CURRENT_TIMESTAMP)")
    return db

def add(db, room, trade, what, who):
    room, trade, what, who = (x.strip() for x in (room, trade, what, who))
    if not all((room, trade, what, who)):
        raise ValueError("Fill in the room, the trade, what's wrong and your name")
    n = db.execute("INSERT INTO item (room, trade, what) VALUES (?, ?, ?)", (room, trade, what)).lastrowid
    db.execute("INSERT INTO log (item, who, did) VALUES (?, ?, 'added')", (n, who))
    db.commit()
    return n

def move(db, n, did, who):
    who, item = who.strip(), db.execute("SELECT * FROM item WHERE id = ?", (n,)).fetchone()
    if not item or not who:
        raise ValueError("We need a real item and your name")
    to = MOVES.get((item["state"], did))
    if not to:
        raise ValueError(f"Can't do that while it's {item['state']}")
    if did == "good" and who.lower() == item["fixed_by"].lower():
        raise ValueError("Nobody inspects his own work")
    db.execute("UPDATE item SET state = ?, fixed_by = ? WHERE id = ?", (to, who if did == "fixed" else item["fixed_by"], n))
    db.execute("INSERT INTO log (item, who, did) VALUES (?, ?, ?)", (n, who, did))
    db.commit()
    return to

def left(db):
    return db.execute("""SELECT trade, SUM(state = 'open') AS open, SUM(state = 'ready') AS ready FROM item
                         WHERE state != 'closed' GROUP BY trade ORDER BY open DESC, trade""").fetchall()
