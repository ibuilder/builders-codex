# docks.py - the Empire State Building took over 200 trucks a day through one driveway. Could yours?
import math
def docks(trucks, hours, unload):             # how many unloading spots keep the street clear?
    gap = hours * 60 / trucks                 # minutes between arrivals
    return gap, math.ceil(unload / gap)
for name, trucks, hours, unload in (("Empire State Building", 200, 8, 10), ("Your busy day", 28, 9, 35), ("Your concrete day", 47, 6, 12)):
    gap, spots = docks(trucks, hours, unload)
    print(f"{name:22} {trucks:4} trucks, one every {gap:4.1f} minutes. Unload in {unload} and you need {spots} spots")
