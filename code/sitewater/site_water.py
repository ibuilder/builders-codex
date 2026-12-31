# site_water.py - four water questions to ask about a site before anything else. Made up
ACRE, GALLONS = 43_560, 7.48                                    # square feet in an acre, gallons in a cubic foot

print("1. Is there enough to fight a fire?")
static, residual, flowed = 62, 48, 1_060                        # psi, psi, gallons a minute, from a hydrant flow test
at_20 = flowed * ((static - 20) / (static - residual)) ** 0.54  # the standard hydrant formula
need = 1_500                                                    # what the fire marshal asked for
print(f"   The main can give {at_20:,.0f} gallons a minute at 20 psi.\n   We need {need:,}. {'Good' if at_20 >= need else 'Tank and pump'}\n")

print("2. Where does the rain go?")
storm, minutes_rain = 3.5, 2.0                                  # inches an hour at the worst, inches in the whole storm
for name, runs_off in [("Meadow, before us", 0.20), ("Bare packed dirt", 0.55), ("Roof and paving", 0.90)]:
    acres = 2.0
    peak = runs_off * storm * acres                             # cubic feet a second
    hold = runs_off * minutes_rain / 12 * acres * ACRE * GALLONS
    print(f"   {name:18} {peak:4.1f} cubic feet a second at its worst, {hold:7,.0f} gallons")

print("\n3. What about the hole?")
hole, rain, seep, pump = 24_000, 2.0, 60, 250     # sq ft, inches, then gallons a minute: groundwater, pump
rain_in = hole * rain / 12 * GALLONS
print(f"   A {rain:.0f}-inch storm drops {rain_in:,.0f} gallons in it. One pump clears that in {rain_in / (pump - seep) / 60:.1f} hours,")
print(f"   and it runs {seep / pump:.0%} of every day just for the groundwater: {seep * 60 * 24:,} gallons a day")

print("\n4. What does the job itself drink?")
people = 135
uses = {"Drinking, two gallons each": people * 2, "Washing hands and tools": people * 3, "Dust, two passes of a water truck": 2 * 4_000,
        "Truck wash-out": 6 * 100}
for use, gallons in uses.items(): print(f"   {use:34} {gallons:7,.0f} gallons a day")
print(f"   {'Together':34} {sum(uses.values()):7,.0f}, before you fill or flush a single pipe")
