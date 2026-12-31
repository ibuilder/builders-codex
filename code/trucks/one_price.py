# one_price.py - labor, equipment, material and the truck, in one price. Made-up numbers
# people, $ an hour with burden
crew = [("Foreman", 1, 102), ("Pipefitters", 3, 94), ("Laborer", 1, 71), ("Operator", 1, 98)]
# $ an hour, fuel included
machines = [("Excavator", 145), ("Trench box", 22), ("Plate compactor", 9)]
material, freight, waste = 38.50, 2.10, 0.05      # $ a foot of 8-inch water main
FEET_A_DAY, HOURS = 120, 8

def price(feet, what):
    labor = sum(n * rate for _, n, rate in crew) * HOURS / feet
    equipment = sum(rate for _, rate in machines) * HOURS / feet
    stuff = material * (1 + waste) + freight
    print(f"{what}: {feet} feet a day")
    print(f"  labor ${labor:.2f} + machines ${equipment:.2f} + pipe and freight ${stuff:.2f} = ${labor + equipment + stuff:.2f} a foot")
    return labor + equipment + stuff

good = price(FEET_A_DAY, "Dry trench, pipe at the hole")
mud = price(75, "Mud, or pipe across the site")
print(f"\nOn 900 feet that's ${(mud - good) * 900:,.0f}. The pipe costs the same. The day doesn't.")
