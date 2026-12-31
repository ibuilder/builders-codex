# lot.py - read one real tax lot from New York City's open data. This is the actual record, saved to a file
import json, pathlib
lot = json.loads((pathlib.Path(__file__).parent / "empire_state.json").read_text())
borough, block, number = lot["bbl"][0], int(lot["bbl"][1:6]), int(lot["bbl"][6:])
built = lot["bldgarea"] / lot["lotarea"]                  # floor area ratio: floors stacked against the ground
allowed = lot["commfar"] * lot["lotarea"]
print(f"{lot['address']}, borough {borough}, block {block}, lot {number}. Zoned {lot['zonedist1']} and {lot['zonedist2']}")
print(f"The lot is {lot['lotarea'] / 43_560:.1f} acres. The building went up in {lot['yearbuilt']}")
print(f"There are {built:.1f} square feet of building for every square foot of land")
print(f"The city's file lists {lot['commfar']:.0f} for a new one. That's {allowed / 1e6:.1f} million square feet, not {lot['bldgarea'] / 1e6:.1f}")
