# three_statements.py - one building, three reports, and they have to agree
# Millions of dollars. Made-up numbers: two years to build, then three to run.
RATE, LIFE = 0.065, 39                        # loan interest; years to wear out a building
have = dict(cash=0.0, owed_to_us=0.0, land=0.0, building=0.0, worn=0.0,     # what we have
            loan=0.0, we_owe=0.0, owners_put_in=0.0, kept=0.0)              # where it came from

years = [  # land, hard, soft, owners' cash, rent earned, running costs, still owed to us, bills we owe
    dict(name="Build 1", land=10, hard=15, soft=5, owners=22),
    dict(name="Build 2", hard=25, soft=3),
    dict(name="Run 1", rent=5.6, running=2.9, late=0.3, bills=0.2),
    dict(name="Run 2", rent=8.4, running=3.2, late=0.4, bills=0.3),
    dict(name="Run 3", rent=8.7, running=3.3, late=0.3, bills=0.3),
]
print(f"{'':9}{'NOI':>6}{'profit':>8} |{'operating':>10}{'investing':>10}{'financing':>10} |{'have':>7}{'owe':>7}{'ours':>7}")
for y in years:
    get = lambda key: y.get(key, 0)
    land, project = get("land"), get("hard") + get("soft")
    start_cash = have["cash"]
    if land or project:                       # BUILDING: nothing here is an expense yet
        need = max(0, land + project - get("owners") - have["cash"])
        interest = RATE * (have["loan"] + need / 2)            # part of what the building cost
        borrowed = need + interest
        noi = profit = operating = 0
        investing = -(land + project + interest)
        financing = get("owners") + borrowed
        have["land"] += land
        have["building"] += project + interest
        have["owners_put_in"] += get("owners")
        have["loan"] += borrowed
    else:                                     # RUNNING: now it earns, costs and wears out
        noi = get("rent") - get("running")
        interest = RATE * have["loan"]
        wear = have["building"] / LIFE        # depreciation: a cost, but no check is written
        profit = noi - interest - wear
        more_late, more_bills = get("late") - have["owed_to_us"], get("bills") - have["we_owe"]
        operating = profit + wear - more_late + more_bills
        paid_down, investing = 0.5, 0
        to_owners = max(0, have["cash"] + operating - paid_down - 0.5)      # keep half a million
        financing = -paid_down - to_owners
        have["loan"] -= paid_down
        have["worn"] += wear
        have["owed_to_us"], have["we_owe"] = get("late"), get("bills")
        have["kept"] += profit - to_owners
    have["cash"] = start_cash + operating + investing + financing
    own = have["cash"] + have["owed_to_us"] + have["land"] + have["building"] - have["worn"]
    owe = have["loan"] + have["we_owe"]
    ours = have["owners_put_in"] + have["kept"]
    assert abs(own - owe - ours) < 1e-9, "The balance sheet doesn't balance. Stop."
    print(f"{y['name']:9}{noi:6.2f}{profit:8.2f} |{operating:10.2f}{investing:10.2f}{financing:10.2f} |{own:7.2f}{owe:7.2f}{ours:7.2f}")

worth = (years[-1]["rent"] - years[-1]["running"]) / 0.07
print(f"\nThe balance sheet says the property is worth {have['land'] + have['building'] - have['worn']:.1f}.")
print(f"A buyer paying a 7% cap rate says {worth:.1f}.")
