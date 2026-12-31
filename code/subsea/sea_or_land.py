# sea_or_land.py - put every choice on the same line: dollars a month for each kilowatt of computers
POWER = 122                            # dollars a megawatt-hour, New York
RATE, YEARS = 0.10, 15                 # what the money costs, and how long the building earns

def monthly(build, upkeep, pue, power=POWER, rate=RATE):
    """build: $ millions a megawatt. upkeep: $ a kW each month. pue: total power over computer power."""
    payment = rate * (1 + rate) ** YEARS / ((1 + rate) ** YEARS - 1)    # like a mortgage
    return build * 1000 * payment / 12 + upkeep + pue * power * 8.76 / 12

choices = {                            # build, upkeep, pue
    "Container on land":     (8.0, 30, 1.15),
    "One pod at a pier":     (9.6, 45, 1.10),
    "Big hall on land":      (14.6, 22, 1.15),
    "Field on the seabed":   (20.3, 45, 1.05),
}
for name, (build, upkeep, pue) in choices.items():
    print(f"{name:22} ${monthly(build, upkeep, pue):4.0f} a month")

print("\nWhat if the seabed...")
land = monthly(*choices["Big hall on land"])
for name, cost in {
    "was four times bigger":        monthly(15.4, 45, 1.05),
    "had power for $45":            monthly(20.3, 45, 1.05, power=45),
    "cost no more to look after":   monthly(20.3, 22, 1.05),
    "was built for $9.4M a MW":     monthly(9.4, 45, 1.05),
}.items():
    print(f"  {name:28} ${cost:4.0f}   {'beats land' if cost < land else 'still loses'}")
