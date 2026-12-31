# watch.py - read the survey points on the wall every morning, and say something before the wall does
SLOW, STOP = 0.75, 1.25                            # inches. The shoring engineer sets these, not you
days = [1, 3, 5, 8, 10, 12, 15]
points = {"P-1, north wall": [0, 0.05, 0.10, 0.12, 0.12, 0.14, 0.15],
          "P-2, by the old church": [0, 0.08, 0.15, 0.30, 0.42, 0.58, 0.85],
          "P-3, by the street": [0, 0.05, 0.10, 0.18, 0.27, 0.38, 0.50]}
for name, moved in points.items():
    now = moved[-1]
    pace = (moved[-1] - moved[-3]) / (days[-1] - days[-3])          # inches a day, lately
    before = (moved[2] - moved[0]) / (days[2] - days[0])            # and in the first week
    left = (STOP - now) / pace if pace > 0 else 999
    word = "STOP. Get people out and call" if now >= STOP else "CALL the engineer now" if now >= SLOW else "keep reading"
    if word == "keep reading" and left < 21:
        word = "inside the limit, but call anyway"
    print(f"{name:24}{now:5.2f} in  {pace:.3f} a day, was {before:.3f}   {word}" + (f". {left:.0f} days to the limit" if left < 30 else ""))
