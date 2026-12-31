# pour_trucks.py - how many concrete trucks does this pour need so the pump never waits?
import math
YARDS, TRUCK = 240, 10                      # cubic yards in the pour, cubic yards a truck
PUMP = 60                                   # yards an hour the crew can really place
LOAD, DRIVE_OUT, UNLOAD, WASH, DRIVE_BACK = 12, 35, 10, 10, 30     # minutes
LIMIT = 90                                  # minutes from water in the mix to empty. Agree yours with the supplier

def plan(drive_out, drive_back):
    loads = math.ceil(YARDS / TRUCK)
    every = TRUCK / PUMP * 60               # a truck has to show up this often
    trip = LOAD + drive_out + UNLOAD + WASH + drive_back
    trucks = math.ceil(trip / every)
    age = LOAD + drive_out + UNLOAD         # how old the last of the load is, if nobody waits in line
    return loads, every, trucks, age

for name, out, back in [("Quiet road", DRIVE_OUT, DRIVE_BACK), ("Rush hour", 65, 55)]:
    loads, every, trucks, age = plan(out, back)
    print(f"{name}: {loads} loads, one every {every:.0f} minutes, {trucks} trucks going around")
    print(f"  The load is {age} minutes old when the truck is empty. {LIMIT - age} to spare")
print(f"\nPour takes {YARDS / PUMP:.0f} hours. If trucks come every 15 minutes instead, it takes {YARDS / TRUCK * 15 / 60:.0f}")
