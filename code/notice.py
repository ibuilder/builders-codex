# notice.py - how long do you have to tell somebody? Miss the notice and you can lose the claim
from datetime import date, timedelta
TODAY = date(2027, 3, 15)
RULES = {"Hidden condition": 14, "Owner delay": 21, "Extra work ordered": 7}     # days. Made up. Read YOUR contract
events = [("Rock where the borings said clay", "Hidden condition", date(2027, 3, 3)),
          ("Door hardware approved late", "Owner delay", date(2027, 2, 20)),
          ("Architect moved a wall by email", "Extra work ordered", date(2027, 3, 12))]
for what, kind, seen in sorted(events, key=lambda e: e[2] + timedelta(days=RULES[e[1]])):
    due = seen + timedelta(days=RULES[kind])
    left = (due - TODAY).days
    print(f"{due:%b %d}  {what:34} {'LATE by ' + str(-left) + ' days. Call counsel' if left < 0 else str(left) + ' days left'}")
