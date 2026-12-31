# warm_water.py - where does the heat go? A first look, not a permit study
HEAT_PER_POD = 2_556                   # kilowatts into the sea from one pod
DENSITY, HEAT_CAPACITY = 1025, 3.99    # seawater: kilograms in a cubic meter, kilojoules to warm a kilogram 1 degree

def warming(pods, current, wide, deep):
    """Water flows past, picks up the heat and leaves warmer. Degrees C, once it's mixed."""
    water = current * wide * deep * DENSITY          # kilograms passing every second
    return pods * HEAT_PER_POD / (water * HEAT_CAPACITY)

print("Pods   Current        Mixed through    Warmer by")
for pods, current, deep in ((1, 0.10, 10), (11, 0.10, 10), (11, 0.10, 5), (11, 0.02, 5)):
    print(f"{pods:3}    {current:.2f} m/s       {deep:3} meters     {warming(pods, current, 150, deep):6.3f} C")
