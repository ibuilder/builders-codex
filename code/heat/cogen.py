# cogen.py - one engine that makes power and heat. Worth it only if somebody uses the heat. Made-up prices
KW, HOURS = 1_000, 6_500                                           # size, hours a year it runs
FUEL_IN = KW * 3_412 / 0.38                                        # BTU an hour. 38% becomes electricity
HEAT = FUEL_IN * 0.42                                              # another 42% can be caught as hot water
GAS, POWER, UPKEEP, PRICE = 9.0, 0.12, 0.02, 3_200_000             # $ a million BTU, $ a kWh, $ a kWh, $ to build

for used in (0.95, 0.50, 0.10):                                    # share of the heat somebody really needs
    spend = FUEL_IN / 1e6 * HOURS * GAS + KW * HOURS * UPKEEP
    save = KW * HOURS * POWER + HEAT * used / 0.85 / 1e6 * HOURS * GAS     # the boiler you didn't run
    good = 0.38 + 0.42 * used
    net = save - spend
    print(f"{used:4.0%} of the heat used: {good:.0%} of the fuel does something, "
          f"saves ${net:,.0f} a year, pays back in {PRICE / net:.1f} years")
