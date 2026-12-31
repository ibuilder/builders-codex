# feed_town.py - how much growing surface does a town's salad need?
people = 11_000                      # an average American city or town
KG = 0.4536                          # kilograms in a pound

# crop: (lb a person eats a year, kg grown per square meter a year, share that gets sold)
crops = {
    "Greens":               (28.6, 82.5, 0.90),
    "Tomatoes":             (19.0, 50.0, 0.92),
    "Peppers and cucumbers": (18.9, 40.0, 0.92),
    "Strawberries":         (8.0, 35.0, 0.85),
    "Mushrooms":            (2.6, 100.0, 0.90),
    "Herbs":                (0.8, 35.0, 0.85),
}

total = 0
for crop, (eaten, grown, sold) in crops.items():
    area = people * eaten * KG / grown / sold
    total += area
    print(f"{crop:22} {area:6,.0f} square meters")
print(f"{'All of it':22} {total:6,.0f} square meters, or {total / 4047:.1f} acres")

# Now try to grow EVERYTHING they eat under lamps
kwh_per_person_per_day = 117         # from the Espalier study
megawatts = people * kwh_per_person_per_day / 24 / 1000
print(f"\nA whole diet under lamps: {megawatts:.0f} megawatts, day and night")
