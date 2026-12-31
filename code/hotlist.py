# hotlist.py - rank what needs attention, and say why
from datetime import date

today = date(2027, 3, 1)
weight = {"notice": 1.0, "safety": 0.9, "change order": 0.7, "rfi": 0.5}

items = [
    # kind, title, dollars at stake, deadline
    ("rfi",          "RFI-112 curtain wall anchors",  0,       date(2027, 3, 4)),
    ("notice",       "Delay notice, site conditions", 180_000, date(2027, 3, 3)),
    ("change order", "PCO-088 dock slab",             45_000,  date(2027, 3, 12)),
    ("safety",       "Missing guardrail, level 3",    0,       date(2027, 3, 1)),
]

def score(kind, dollars, deadline):
    days = (deadline - today).days
    urgency = 1.0 if days <= 1 else 0.8 if days <= 3 else 0.5 if days <= 14 else 0.2
    money = min(dollars / 200_000, 1.0)
    impact = 0.7 * weight[kind] + 0.3 * money
    return round(100 * (0.45 * urgency + 0.55 * impact)), days

ranked = []
for kind, title, dollars, deadline in items:
    points, days = score(kind, dollars, deadline)
    ranked.append((points, title, f"{kind}, due in {days} days, ${dollars:,} at stake"))

for points, title, why in sorted(ranked, reverse=True):
    print(f"{points:3}  {title:32} {why}")
