# tank_and_gray.py - how hard the water pushes, and how much of it can work twice. Made-up building, round numbers
FLOORS, HEIGHT, TANK_ABOVE, PEOPLE = 20, 10, 30, 240       # feet a floor, feet from the top floor up to the tank
print("Floor   Push from the tank")
for floor in (20, 15, 10, 5, 1):
    psi = ((FLOORS - floor) * HEIGHT + TANK_ABOVE) * 0.433
    print(f"{floor:5} {psi:8.0f} psi   {'add a reducing valve' if psi > 80 else ''}")
gray = {"Showers and tubs": 13, "Washing machines": 9, "Bathroom sinks": 4}                # gallons a person, each day
wants = {"Flushing toilets": 7, "Cooling tower, on a hot day": 12}
have, need = sum(gray.values()) * PEOPLE, sum(wants.values()) * PEOPLE
print(f"Gray water made each day    {have:6,} gallons")
print(f"Water that needn't be clean {need:6,} gallons")
kept = min(have * 0.9, need)                                                               # a tenth is lost in cleaning
print(f"Used twice                  {kept:6,.0f} gallons, {kept * 365 / 1e6:.1f} million a year")
print(f"At $15 a thousand gallons, that's ${kept * 365 / 1000 * 15:,.0f} a year, before you pay to run the system")
