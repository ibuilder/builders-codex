# waterfall.py - who gets paid, in what order
from development import deal_flows, irr

LP_SHARE = 0.90          # investors put in 90%, the sponsor 10%
TIERS = [                # (return the investors must reach, sponsor's extra share of this tier)
    (0.08, 0.00),        # 1. everyone's money back plus 8% a year
    (0.12, 0.20),        # 2. then 20% extra to the sponsor until investors reach 12%
    (0.16, 0.30),        # 3. then 30% extra until 16%
    (None, 0.40),        # 4. then 40% extra on whatever is left
]

def waterfall(flows):
    owed = {hurdle: 0.0 for hurdle, _ in TIERS if hurdle}
    investors, promote = [], []
    for cash in flows:
        for hurdle in owed:                       # the unpaid balance grows every year
            owed[hurdle] *= 1 + hurdle
        if cash <= 0:                             # money going in
            for hurdle in owed:
                owed[hurdle] -= cash
            investors.append(cash)
            promote.append(0.0)
            continue
        left, to_investors, to_sponsor = cash, 0.0, 0.0
        for hurdle, extra in TIERS:               # fill each bucket, then spill to the next
            need = max(owed[hurdle], 0) / (1 - extra) if hurdle else left
            pay = min(left, need)
            to_investors += pay * (1 - extra)
            to_sponsor += pay * extra
            for h in owed:
                owed[h] -= pay * (1 - extra)
            left -= pay
        investors.append(to_investors)
        promote.append(to_sponsor)
    lp = [LP_SHARE * f for f in investors]
    gp = [(1 - LP_SHARE) * f + p for f, p in zip(investors, promote)]
    return lp, gp, sum(promote)

if __name__ == "__main__":
    for label, noi in [("Base case", 7_600_000), ("Income 10% less", 6_840_000), ("Income 20% less", 6_080_000)]:
        flows = deal_flows(noi=noi)
        lp, gp, extra = waterfall(flows)
        assert abs(sum(lp) + sum(gp) - sum(flows)) < 0.01      # every dollar lands somewhere
        print(f"{label:16} deal {irr(flows):5.1%}   investors {irr(lp):5.1%}   "
              f"sponsor {irr(gp):5.1%}   promote ${extra:,.0f}")
