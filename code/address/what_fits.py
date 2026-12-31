# what_fits.py - one row of city data to the biggest building the first rules allow. A real lot in the Bronx
import json, math, pathlib
lot = json.loads((pathlib.Path(__file__).parent / "bronx_lot.json").read_text())
HEIGHT = {"R6B": (55, 65)}                      # feet: the usual limit, and the one with affordable homes
COVER, SF_PER_HOME, FLOOR = 0.80, 680, 10.17    # lot you may cover, zoning's homes rule, feet a story

print(f"{lot['lotfront']} by {lot['lotdepth']} feet in the {lot['borough']}, zoned {lot['zonedist1']}")
for name, ratio, tall in zip(("Usual rules", "With affordable homes"), (lot["residfar"], lot["affresfar"]),
                             HEIGHT[lot["zonedist1"]]):
    area = lot["lotarea"] * ratio
    fewest = math.ceil(area / (lot["lotarea"] * COVER))
    homes = int(area / SF_PER_HOME + 0.25)      # three quarters of a home counts as a whole one
    print(f"  {name:22} {area:6,.0f} sq ft   {fewest} to {int(tall / FLOOR)} floors   {homes} homes at most")
