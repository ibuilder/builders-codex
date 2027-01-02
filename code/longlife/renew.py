# renew.py - keep the tenant you have, or find a new one? Made-up office lease, dollars a square foot
FEET, RENT, YEARS = 10_000, 50, 10
choices = {  # months empty, months free, money to fix up the space, broker's share of the rent
    "Keep him": dict(empty=0, free=2, fit_out=15, broker=0.02),
    "Find a new one": dict(empty=9, free=8, fit_out=85, broker=0.04)}
left = {}
for name, c in choices.items():
    lost = RENT * (c["empty"] + c["free"]) / 12
    cost = lost + c["fit_out"] + RENT * YEARS * c["broker"]
    left[name] = (RENT * YEARS - cost) * FEET
    print(f"{name:15} costs ${cost:6.2f} a foot, leaves ${left[name] / 1e6:.2f} million over {YEARS} years")
gap = left["Keep him"] - left["Find a new one"]
print(f"A good tenant who stays is worth ${gap / 1e6:.2f} million. Fix his air conditioning")
