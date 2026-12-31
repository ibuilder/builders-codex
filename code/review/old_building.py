# old_building.py - does this old building pass the first money test for the federal historic credit? Made up
paid, land, depreciation, improvements = 2_400_000, 700_000, 310_000, 60_000
rehab, wont_count = 3_900_000, 650_000             # the addition, the parking lot and the furniture don't count
basis = paid - land - depreciation + improvements
counts = rehab - wont_count
print(f"Adjusted basis ${basis:,}. Work that counts ${counts:,}")
if counts <= max(basis, 5_000):
    print("Not substantial. No credit")
else:
    credit = 0.20 * counts
    print(f"Substantial. Credit ${credit:,.0f}, taken as ${credit / 5:,.0f} a year for five years")
    for year in range(1, 6):
        print(f"  sell in year {year}: give back ${credit * (6 - year) / 5:,.0f}")
