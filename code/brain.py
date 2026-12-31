# brain.py - the smallest building brain: sense, think, act, and tell somebody
WANT, WIDE = 72, 2                            # degrees we want, and how far it may drift
rooms = {  # name: (temperature, people inside, air quality in ppm of CO2)
    "Lobby": (75.5, 14, 640), "Conference": (73.0, 18, 1350),
    "Office 12": (77.0, 0, 430), "Data closet": (91.0, 0, 420), "Nurse station": (None, 3, 600),
}
def think(name, temp, people, co2):
    if temp is None:
        return "ALARM  sensor is silent. Hold the last setting and send a person"
    if name == "Data closet" and temp > 85:
        return "ALARM  too hot. Cool it, and call facilities now"
    if people == 0:
        return "rest   nobody's here, so stop cooling"
    orders = []
    if temp > WANT + WIDE:
        orders.append("cool")
    if temp < WANT - WIDE:
        orders.append("heat")
    if co2 > 1000:
        orders.append("open the fresh air")
    return "act    " + " and ".join(orders) if orders else "hold   it's fine"

for name, (temp, people, co2) in rooms.items():
    print(f"{name:14}{think(name, temp, people, co2)}")
