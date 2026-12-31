# my_word.py - keep score on yourself, before you keep score on anybody else
from datetime import date
TODAY = date(2027, 3, 12)
promises = [   # to whom, what, due, day it was done, day you warned them. Made up
    ("Foreman, drywall", "Lights on level 3", date(2027, 3, 2), date(2027, 3, 2), None),
    ("Owner", "Revised budget", date(2027, 3, 5), date(2027, 3, 8), date(2027, 3, 3)),
    ("Bay Mechanical", "Answer on the sleeve", date(2027, 3, 4), date(2027, 3, 9), None),
    ("Apprentice", "Teach her the level", date(2027, 3, 10), None, None)]
kept = 0
for who, what, due, done, warned in promises:
    if done and done <= due: result, kept = "kept", kept + 1
    elif warned and warned < due: result = "late, but you told them first"
    elif done: result = "late, and they found out by themselves. Go say sorry"
    elif TODAY > due: result = "still owed. Do it today"
    else: result = "not due yet"
    print(f"{who:18}{what:22}{result}")
print(f"\nKept on time: {kept} of {len(promises)}")
