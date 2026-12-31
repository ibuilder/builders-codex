# hoist.py - can one hoist feed the building?
minutes_a_day = 9 * 60          # hoist hours, after safety checks
round_trip    = 9               # minutes, loaded and back
people_trips  = 14              # morning, lunch and evening

deliveries = {                  # loads a day at the busiest point
    "Drywall": 16, "Duct and pipe": 12, "Ceilings": 6,
    "Doors and frames": 4, "Tile and stone": 7, "Trash out": 10,
}

available = minutes_a_day // round_trip - people_trips
wanted = sum(deliveries.values())
print(f"Loads available {available}, loads wanted {wanted}")
if wanted > available:
    print(f"Short {wanted - available} loads a day. Add a hoist, a night shift, or prefabrication.")
