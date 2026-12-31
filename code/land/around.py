# around.py - what's within a five-minute walk of the front door? Real New York lots, saved in lots.csv
import csv, pathlib
from collections import Counter
USE = {"1": "Homes", "2": "Homes", "3": "Homes", "4": "Homes over stores", "5": "Offices and stores",
       "8": "Public and institutions", "9": "Open space", "10": "Parking", "11": "Vacant"}
WALK = 1320                                                # feet, a quarter mile
lots = list(csv.DictReader(open(pathlib.Path(__file__).parent / "lots.csv")))
east_north = lambda lot: (abs(int(lot["east"])), abs(int(lot["north"])))      # feet from the site
on_foot = [lot for lot in lots if sum(east_north(lot)) <= WALK]               # up the avenue, then across
bird = [lot for lot in lots if sum(d * d for d in east_north(lot)) <= WALK ** 2]
print(f"{len(on_foot)} lots on foot, {len(bird)} for a bird")
for use, n in Counter(USE.get(lot["use"], "Other") for lot in on_foot).most_common():
    print(f"  {use:24}{n:>4}  {'#' * round(n / 5)}")
old = sum(0 < int(lot["year"] or 0) < 1940 for lot in on_foot)
print(f"Built before 1940: {old / len(on_foot):.0%}")
