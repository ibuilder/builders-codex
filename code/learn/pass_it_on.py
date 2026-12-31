# pass_it_on.py - what happens if everybody who learns this teaches it? A picture of the idea, not a forecast
YEARS, TEACH, STAY = 5, 2, 0.75        # every 5 years each builder teaches 2 people, and 3 in 4 stay in the trade
builders = 1.0
for year in range(0, 51, YEARS):
    if year % 10 == 0: print(f"Year {year:2}: {builders:7,.0f} {'#' * min(60, round(builders ** 0.5))}")
    builders += builders * TEACH * STAY
