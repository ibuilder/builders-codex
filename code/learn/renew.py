# renew.py - whose card runs out before the job does? Made-up people. Get the real rules from whoever issued the card
from datetime import date, timedelta
TODAY, JOB_ENDS = date(2027, 3, 1), date(2028, 6, 30)
cards = [  # who, what, runs out, class hours needed, hours done, weeks to renew
    ("Rosa",  "Superintendent license", date(2027, 5, 15), 7, 7, 8),
    ("Dev",   "Crane operator card",    date(2028, 2, 1),  0, 0, 12),
    ("Ines",  "Architect license",      date(2027, 12, 31), 12, 4, 2),
    ("Marcus", "First aid and CPR",     date(2027, 2, 20), 4, 0, 1),
    ("Rosa",  "Safety manager card",    date(2029, 1, 10), 8, 0, 6)]

for who, card, ends, need, done, weeks in sorted(cards, key=lambda c: c[2] - timedelta(weeks=c[5])):
    start = ends - timedelta(weeks=weeks)
    if ends < TODAY: word = "RAN OUT. Stop today"
    elif ends > JOB_ENDS: word = "good past the end of the job"
    else: word = "start NOW" if start <= TODAY + timedelta(days=30) else f"start by {start:%b %d, %Y}"
    if need > done and ends <= JOB_ENDS: word += f", {need - done} class hours to go"
    print(f"{who:7} {card:23} {ends:%b %d, %Y}   {word}")
