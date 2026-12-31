# backup.py - the second set, kept off site. Then prove you can open it
import sqlite3, sys
from datetime import datetime
from pathlib import Path
folder = Path(sys.argv[1] if len(sys.argv) > 1 else "backups")
folder.mkdir(exist_ok=True)
copy = folder / f"punch-{datetime.now():%Y-%m-%d-%H%M%S}.db"
with sqlite3.connect("punch.db") as live, sqlite3.connect(copy) as safe:
    live.backup(safe)                              # safe to run while people are using it
count = lambda file: sqlite3.connect(file).execute("SELECT COUNT(*) FROM item").fetchone()[0]
print(f"{copy.name}: {count(copy)} items, {'matches the live one' if count(copy) == count('punch.db') else 'DOES NOT MATCH'}")
