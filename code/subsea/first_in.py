# first_in.py - the seabed opens today. Land waits for a power connection. Who comes out ahead?
def worth(build, upkeep, rent, wait=0, rate=0.10, years=15):
    """Dollars a kilowatt in today's money. The tenant pays rent and the power bill."""
    income = (rent - upkeep) * 12
    return (income * (1 - (1 + rate) ** -years) / rate - build * 1000) / (1 + rate) ** wait

print("Rent a kW    Seabed today    Land in 5 years")
for rent in (160, 185, 260, 300, 400):
    sea, land = worth(20.3, 36, rent), worth(14.6, 22, rent, wait=5)    # 36: upkeep 45, less 9 saved on power
    print(f"${rent:<10} {sea:12,.0f} {land:16,.0f}    {'seabed' if sea > land else 'land'}")
