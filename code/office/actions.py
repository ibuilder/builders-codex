# actions.py - turn messy meeting notes into a list with a name and a date on every line
import re
NOTES = """Owner meeting, March 2
talked about lobby stone again, everyone likes the lighter one
Maria to send door hardware submittal by 3/5
crane permit?? 
Lee will confirm panel lead time by 3/4
Need a decision on the canopy
Ruiz to walk level 3 with inspector by 3/3"""
found, loose = [], []
for line in NOTES.splitlines()[1:]:
    match = re.match(r"(\w+) (?:to|will) (.+?) by (\d+)/(\d+)", line.strip())
    if match:
        who, what, month, day = match.groups()
        found.append((int(month), int(day), who, what))
    elif re.search(r"\?\?|\bneed\b|\bdecision\b", line, re.I):
        loose.append(line.strip())
for month, day, who, what in sorted(found):
    print(f"[ ] {month}/{day}  {who:6} {what}")
print("\nNobody owns these yet. Fix that before people leave the room:")
for line in loose:
    print("  ", line)
