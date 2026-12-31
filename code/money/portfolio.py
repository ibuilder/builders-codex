# portfolio.py - three good projects can still go broke together. Watch the cash, year by year
CASH = 34_000_000
projects = {   # money in (minus) and money out, in millions, year by year. Made up
    "Garden apartments": [-8, -4, 0, 1, 18],
    "Warehouse":         [0, -9, -2, 14, 0],
    "Office to housing": [0, -6, -4, -5, 2]}

def cash_line(late=()):
    left, line = CASH / 1e6, []
    for year in range(5):
        for name, flow in projects.items():
            if name in late and flow[year] > 0:       # the good news comes a year later
                continue
            left += flow[year]
            if name in late and year and flow[year - 1] > 0:
                left += flow[year - 1]
        line.append(left)
    return line

for title, late in (("On time", ()), ("Warehouse sells a year late", ("Warehouse",))):
    line = cash_line(late)
    print(f"{title:28}" + "".join(f"{x:>7.0f}" for x in line) + ("   OUT OF CASH" if min(line) < 0 else ""))
