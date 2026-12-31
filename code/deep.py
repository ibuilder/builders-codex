# deep.py - why the seabed is hard: the weight of the water
SEAWATER, G = 1025, 9.81                      # kilograms in a cubic meter, and gravity
WINDOW = 3.1416 * 0.15 ** 2                   # square meters in a window one foot across
for name, meters in (("A deep swimming pool", 5), ("Benthos Station", 4000), ("Ondine, all the way down", 6000)):
    pressure = SEAWATER * G * meters          # newtons on each square meter
    print(f"{name:26}{meters:6,} m   {pressure / 101325 + 1:5.1f} atmospheres   {pressure * WINDOW / 9810:6.1f} metric tons on one small window")
