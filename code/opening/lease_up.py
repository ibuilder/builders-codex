# lease_up.py - the building's done. How long until it pays for itself? Made-up numbers
HOMES, RENT = 180, 3_400                                  # homes, dollars a month
FIXED, EACH = 145_000, 650                                # running costs a month, plus dollars for each full home
LOAN = 235_000                                            # interest a month
def fill(signed_a_month, signed_early, free_months=1):
    full, month, hole, worst = signed_early, 1, 0, 0
    while True:
        paying = max(0, full - signed_a_month * free_months)          # new people get a free month
        left = paying * RENT - FIXED - full * EACH - LOAN
        hole += left; worst = min(worst, hole)
        if left >= 0: return month, -worst
        full = min(int(HOMES * 0.95), full + signed_a_month); month += 1
for name, pace, early in [("Start leasing on opening day", 14, 0), ("Start four months early", 14, 45), ("Slow market", 8, 0)]:
    month, cash = fill(pace, early)
    print(f"{name:29} breaks even in month {month:2}, and needs ${cash / 1e6:.1f} million to get there")
