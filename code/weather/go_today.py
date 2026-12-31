# go_today.py - the forecast against the work. A reminder list, never a permission slip
LIMITS = {   # example limits. Replace every one with your crane chart, your spec and your supplier's sheet
    "Tower crane":     dict(gust=30, lightning=True),
    "Slab pour":       dict(low=40, high=95, rain=0.10),
    "Roof membrane":   dict(low=40, gust=25, rain=0.0),
    "Curtain wall":    dict(gust=20, rain=0.05),
    "Fireproofing":    dict(low=40, rain=0.10),
    "Drywall inside":  dict(needs_dry_building=True),
}
FORECAST = [   # typed in, or read from weather.gov
            dict(day="Mon", low=44, high=61, gust=18, rain=0.0, lightning=False),
            dict(day="Tue", low=34, high=52, gust=27, rain=0.0, lightning=False),
            dict(day="Wed", low=47, high=58, gust=38, rain=0.9, lightning=True)]
WATERTIGHT = False

def problems(limit, sky):
    if limit.get("needs_dry_building") and not WATERTIGHT: yield "the building isn't watertight"
    if "low" in limit and sky["low"] < limit["low"]: yield f"low of {sky['low']}"
    if "high" in limit and sky["high"] > limit["high"]: yield f"high of {sky['high']}"
    if "gust" in limit and sky["gust"] >= limit["gust"]: yield f"gusts to {sky['gust']}"
    if "rain" in limit and sky["rain"] > limit["rain"]: yield f"{sky['rain']} inches of rain"
    if limit.get("lightning") and sky["lightning"]: yield "lightning"

for sky in FORECAST:
    print(sky["day"])
    for work, limit in LIMITS.items():
        why = list(problems(limit, sky))
        print(f"  {work:15} {'ASK FIRST: ' + ', '.join(why) if why else 'looks clear'}")
