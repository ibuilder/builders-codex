# winter.py - heat it, or wait for spring? Made-up job
AREA, WEEKS = 40_000, 12                       # square feet to enclose, weeks of real cold
SITE_WEEK = 42_000                             # dollars a week to keep the job open
enclosure = AREA * 3.25                        # sheeting, frames, and somebody to fix it after every windstorm
fuel = 21_000 * WEEKS / 4.3                    # heaters and fuel are priced by the month
fire_watch = 2_600 * WEEKS                     # somebody awake with the heaters, nights and weekends
slower = 0.15 * 96_000 * WEEKS                 # crews in heavy gloves get less done. 15% of the weekly payroll
work_through = enclosure + fuel + fire_watch + slower
wait = SITE_WEEK * WEEKS + 60_000              # the site keeps costing money, and crews have to be brought back
print(f"Work through it  ${work_through:9,.0f}")
print(f"  cover ${enclosure:,.0f}, heat ${fuel:,.0f}, watch ${fire_watch:,.0f}, slower crews ${slower:,.0f}")
print(f"Wait for spring  ${wait:9,.0f}   and the building opens {WEEKS} weeks later")
for weeks in range(1, 53):
    per_week = fuel / WEEKS + fire_watch / WEEKS + slower / WEEKS
    if enclosure + per_week * weeks < SITE_WEEK * weeks + 60_000: break
print(f"Covering it starts to win at {weeks} weeks of cold")
