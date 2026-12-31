# turnover.py - can this piece of the building open by itself? Made-up project
NEEDS = ["two ways out", "fire alarm", "sprinkler", "elevator", "water and toilets", "wall to the work", "path from the street"]
PHASES = {
    "Shops, ground floor":  dict(date="Apr 1",  ready={"two ways out", "fire alarm", "sprinkler", "water and toilets",
                                                       "wall to the work", "path from the street"}, skip={"elevator"}),
    "Homes, floors 2-8":    dict(date="Jun 1",  ready={"two ways out", "fire alarm", "sprinkler", "elevator",
                                                       "water and toilets", "path from the street"}, skip=set()),
    "Homes, floors 9-20":   dict(date="Oct 1",  ready={"two ways out", "sprinkler", "water and toilets"}, skip=set()),
}
for name, p in PHASES.items():
    missing = [n for n in NEEDS if n not in p["ready"] and n not in p["skip"]]
    print(f"{name:20} {p['date']:7} {'ask for the inspection' if not missing else 'NOT YET: ' + ', '.join(missing)}")
