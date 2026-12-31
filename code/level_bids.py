# level_bids.py - put back what each bidder left out, then compare
bids = {"Sub A": 2_100_000, "Sub B": 2_340_000, "Sub C": 2_290_000}
missing = {                                   # what we'd have to add to make them equal
    "Sub A": {"Firestopping": 85_000, "Overtime for tie-ins": 60_000, "Commissioning support": 40_000},
    "Sub B": {},
    "Sub C": {"Overtime for tie-ins": 60_000, "Freight and tax": 95_000},
}
level = {sub: price + sum(missing[sub].values()) for sub, price in bids.items()}
for sub in sorted(level, key=level.get):
    print(f"{sub}  bid ${bids[sub]:>9,}   leveled ${level[sub]:>9,}   left out {len(missing[sub])} things")

print(f"\nSub A beats Sub B by ${bids['Sub B'] - bids['Sub A']:,} as bid, and by ${level['Sub B'] - level['Sub A']:,} once they're level.")
