# well.py - how big a pump, and how fast does the well give out? Made-up well
WATER_AT, DROPS, HILL, FRICTION, PRESSURE = 60, 45, 20, 12, 50     # feet, feet, feet, feet, pounds
GALLONS = 45                                                       # a minute
lift = WATER_AT + DROPS + HILL + FRICTION + PRESSURE * 2.31        # a pound of pressure is 2.31 feet of water
power = GALLONS * lift / 3960 / 0.60                               # 60% of the work reaches the water
print(f"The pump pushes water up {lift:.0f} feet's worth. That takes {power:.1f} horsepower. Buy the next size up")
print(f"This well gives {GALLONS / DROPS:.1f} gallons a minute for each foot the water drops")
print(f"Running four hours in five, that's {GALLONS * 60 * 24 * 0.8:,.0f} gallons a day")
