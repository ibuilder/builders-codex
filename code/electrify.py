# electrify.py - take out the boiler. How big does the electric service get?
HEAT = 2_000_000                              # Btu an hour the building needs on the coldest day
BTU_PER_KW = 3_412
VOLTS, ROOT3, POWER_FACTOR = 480, 1.732, 0.9
print("                         kilowatts   amps at 480 volts")
for name, moved in (("Electric heaters", 1.0), ("Heat pump, bitter cold", 2.0), ("Heat pump, normal day", 3.0)):
    kw = HEAT / BTU_PER_KW / moved            # a heat pump moves 2 or 3 units of heat for each unit it uses
    amps = kw * 1000 / (VOLTS * ROOT3 * POWER_FACTOR)
    print(f"{name:24}{kw:>9,.0f}{amps:>15,.0f}")
