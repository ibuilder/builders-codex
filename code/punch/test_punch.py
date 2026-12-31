# test_punch.py - the inspections. Run it after every change:  python test_punch.py
import punch

def refused(job, *args):
    try:
        job(*args)
    except ValueError as why:
        return str(why)
    raise AssertionError("It should have said no, and it didn't")

db = punch.connect(":memory:")                     # a practice job that disappears when we're done
n = punch.add(db, "204", "Paint", "Scuff by the door", "Rosa")
print("ok  an item goes in as open")
print("ok  no blanks:", refused(punch.add, db, "204", " ", "Scuff", "Rosa"))
print("ok  no skipping steps:", refused(punch.move, db, n, "good", "Rosa"))
assert punch.move(db, n, "fixed", "Luis") == "ready"
print("ok  no checking yourself:", refused(punch.move, db, n, "good", "luis "))
assert punch.move(db, n, "not yet", "Rosa") == "open"
punch.move(db, n, "fixed", "Luis")
assert punch.move(db, n, "good", "Rosa") == "closed" and punch.left(db) == []
print("ok  sent back, fixed again, closed by somebody else")
assert db.execute("SELECT COUNT(*) FROM log").fetchone()[0] == 5
print("ok  the log has five lines, one for each thing that really happened")
