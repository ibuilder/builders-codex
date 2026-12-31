# hotel_swing.py - why a hotel can fill up and go broke in the same year
ROOMS, FIXED = 180, 4_900_000                 # dollars a year, even if nobody comes
PER_NIGHT = 62                                # to clean, check in and feed one more room
print("Full    rate   RevPAR     profit")
for full, rate in ((0.55, 185), (0.65, 200), (0.72, 215), (0.80, 215), (0.80, 180)):
    nights = ROOMS * 365 * full
    profit = nights * (rate * 1.27 - PER_NIGHT) - FIXED     # 27 cents of food and extras
    print(f"{full:4.0%}   ${rate}   ${full * rate:6.2f}  ${profit:>10,.0f}")
