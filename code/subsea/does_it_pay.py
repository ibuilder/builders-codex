# does_it_pay.py - the sea cools for free. Does that pay for building down there?
MEGAWATTS = 24.7                       # computers in one field
SEA_COST = 20.3                        # millions of dollars a megawatt, our estimate
LAND_LOW, LAND_HIGH = 11.0, 16.0       # millions a megawatt on land, before the computers
LAND_PUE, SEA_PUE = 1.20, 1.05         # total power divided by computer power
POWER_PRICE = 90                       # dollars a megawatt-hour

saved = MEGAWATTS * (LAND_PUE - SEA_PUE) * 8760 * POWER_PRICE / 1e6
print(f"Power saved:  ${saved:.1f} million a year")
for land in (LAND_LOW, LAND_HIGH):
    extra = (SEA_COST - land) * MEGAWATTS
    print(f"Against ${land:.0f}M a megawatt on land:  ${extra:3.0f}M extra to build, "
          f"{saved / extra:.1%} a year back, {extra / saved:.0f} years to break even")
