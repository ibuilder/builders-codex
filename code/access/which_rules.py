# which_rules.py - who's asking for access on this job? A list of questions for your architect and lawyer
def rules(job):
    if job["public"] or job["government"]:
        yield "ADA", "2010 ADA Standards for the public and common areas"
    if job["federal_building"]:
        yield "Architectural Barriers Act", "ABA Standards, or UFAS for HUD's own"
    if job["federal_money"]:
        yield "Section 504", "HUD money: UFAS, or the 2010 ADA Standards with HUD's exceptions"
    if job["homes"] >= 4 and job["first_used"] > 1991:
        yield "Fair Housing Act", "every home" if job["elevator"] else "every ground-floor home"
    yield "Building code", "ICC A117.1 as your state adopted it, plus anything local"
jobs = {"Corner cafe": dict(public=1, government=0, federal_building=0, federal_money=0, homes=0, first_used=2027, elevator=0),
        "HUD-funded apartments": dict(public=1, government=0, federal_building=0, federal_money=1, homes=50,
                                      first_used=2028, elevator=1)}
for name, job in jobs.items():
    print(name)
    for law, what in rules(job):
        print(f"  {law:16} {what}")
