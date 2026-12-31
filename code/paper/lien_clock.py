# lien_clock.py - when does your right to a lien run out? Rules read December 2026. Ask a lawyer before you count on one
import calendar
from datetime import date, timedelta

def months(d, n):                      # the same day, n months later
    y, m = divmod(d.month - 1 + n, 12)
    y, m = d.year + y, m + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))

def show(what, d):
    left = (d - today).days
    note = f"{left} days left" if left >= 0 else "GONE"
    print(f"  {what:30}{d:%b %d, %Y}   {note}")

today = date(2027, 6, 1)
first_day, last_day, job_done = date(2026, 9, 14), date(2027, 1, 29), date(2027, 4, 30)

print("New York, a commercial job")
file_by = months(last_day, 8)          # a single-family house gets 4
show("File the lien by", file_by)
show("Then sue or extend it by", months(file_by, 12))
print("New York, one family's house")
show("File the lien by", months(last_day, 4))
print("Arizona")
show("Send the first notice by", first_day + timedelta(days=20))
show("Record the lien by", job_done + timedelta(days=120))
show("Or, if completion is noticed", job_done + timedelta(days=60))
