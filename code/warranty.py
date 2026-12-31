# warranty.py - the dates everyone forgets after the ribbon
from datetime import date, timedelta
turnover = date(2027, 9, 15)
today = date(2028, 7, 20)
calendar = [("Train the owner's staff again", 30), ("First filter change", 90),
            ("Heating season check", 150), ("Cooling season check", 270),
            ("Walk every room before the one-year warranty ends", 330), ("One-year warranty ends", 365)]
for task, days in calendar:
    due = turnover + timedelta(days=days)
    left = (due - today).days
    print(f"{due}  {task:50} {'done or missed' if left < 0 else f'{left} days away'}")
