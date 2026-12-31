# ready.py - may this crew work here today? Paper first, then tools.
from datetime import date
today = date(2027, 5, 3)
job_needs = {  # what this town and this owner ask for, by trade
    "Electrical": ["city license", "permit", "liability", "workers comp"],
    "Roofing":    ["permit", "liability", "workers comp", "hot work permit"],
    "Drywall":    ["liability", "workers comp"],
}
papers = {  # trade: {paper: the day it runs out}
    "Electrical": {"city license": date(2027, 12, 31), "permit": date(2027, 11, 1),
                   "liability": date(2027, 5, 20), "workers comp": date(2027, 9, 1)},
    "Roofing":    {"permit": date(2027, 8, 1), "liability": date(2027, 10, 1), "workers comp": date(2027, 4, 30)},
    "Drywall":    {"liability": date(2028, 1, 1), "workers comp": date(2028, 1, 1)},
}
for trade, needs in job_needs.items():
    stop, soon = [], []
    for paper in needs:
        ends = papers[trade].get(paper)
        if ends is None:
            stop.append(f"no {paper}")
        elif ends < today:
            stop.append(f"{paper} ran out {ends}")
        elif (ends - today).days <= 30:
            soon.append(f"{paper} runs out in {(ends - today).days} days")
    print(f"{trade:11}{'STOP' if stop else 'work'}  {'; '.join(stop + soon)}")
