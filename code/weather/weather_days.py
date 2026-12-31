# weather_days.py - did it really rain more than we planned for? Made-up job, real question
from statistics import mean
# lost days in each month, for each of the last ten years, at the nearest weather station
HISTORY = {"Nov": [3, 4, 2, 5, 3, 4, 3, 2, 4, 3], "Dec": [5, 6, 4, 5, 7, 5, 4, 6, 5, 5], "Jan": [7, 6, 8, 7, 5, 9, 7, 6, 8, 7],
           "Feb": [6, 7, 5, 8, 6, 6, 7, 5, 6, 7], "Mar": [5, 4, 6, 4, 5, 5, 3, 6, 5, 4]}
LOG = {"Nov": 3, "Dec": 9, "Jan": 6, "Feb": 11, "Mar": 4}          # full days lost, from our own daily reports
CRITICAL = {"Nov": 3, "Dec": 7, "Jan": 6, "Feb": 6, "Mar": 4}      # of those, days that hit the critical path
DAY = 6_800                                                        # dollars a day to keep the site open

print("Month  planned  worst in ten  lost  critical  ask for")
ask_total = 0
for month, years in HISTORY.items():
    planned = round(mean(years))
    extra = max(0, CRITICAL[month] - planned)                      # one way to count it. Your contract decides
    ask_total += extra
    odd = "  worse than any of the ten years" if LOG[month] > max(years) else ""
    print(f"{month:5}{planned:9}{max(years):14}{LOG[month]:6}{CRITICAL[month]:10}{extra:9}{odd}")
print(f"\nLost {sum(LOG.values())} days, planned for {sum(round(mean(y)) for y in HISTORY.values())}. Ask for {ask_total} more days.")
print(f"Those {ask_total} days still cost ${ask_total * DAY:,}, and most contracts won't pay it back.")
