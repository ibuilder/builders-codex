# phase1_clock.py - an environmental report goes stale. Which piece runs out before we close?
from datetime import date, timedelta
CLOSING = date(2027, 6, 30)
done = {"Interviews": date(2026, 11, 20), "Lien search": date(2027, 1, 15), "Government records": date(2026, 12, 18),
        "Site visit": date(2027, 1, 12), "Signed declaration": date(2027, 1, 20)}
report = date(2027, 1, 22)
print(f"The cover says {report:%b %d}, so everybody thinks it's good until {report + timedelta(180):%b %d}")
for piece, day in sorted(done.items(), key=lambda x: x[1]):
    dies = day + timedelta(180)
    print(f"  {piece:20} done {day:%b %d}, stale after {dies:%b %d}   " + ("ok" if dies >= CLOSING else "UPDATE before closing"))
print("Too old to patch. Start over" if CLOSING - min(done.values()) > timedelta(365) else "Under a year old, so an update can save it")
