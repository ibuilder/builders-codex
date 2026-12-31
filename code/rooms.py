# rooms.py - a list of rooms becomes an area and a budget
# Same format as Lucero: name, left, bottom, right, top (in meters), type
cottage = [["Living room", 0, 0, 6, 7, "ward"], ["Kitchen and wash", 6, 0, 9, 3.4, "service"],
           ["Quiet room", 6, 3.4, 9, 7, "ward"]]
price = {"ward": 5200, "service": 7400}             # example dollars per square meter

def study(rooms):
    cost = area = 0
    for name, x0, y0, x1, y1, kind in rooms:
        size = (x1 - x0) * (y1 - y0)
        area += size
        cost += size * price[kind]
    return area, cost

area, cost = study(cottage)
print(f"As drawn:           {area:5.1f} square meters   ${cost:,.0f}")
longer = [["Living room", 0, 0, 6, 8, "ward"]] + cottage[1:]
area, cost = study(longer)
print(f"One meter longer:   {area:5.1f} square meters   ${cost:,.0f}")
