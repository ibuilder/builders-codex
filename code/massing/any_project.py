# any_project.py - one brief in, one building out: model, count, first price, plan sheet
# Needs the Massing repository beside it:  PYTHONPATH=massing/services/data/src python any_project.py
import json, pathlib, sys
import ifcopenshell
from aec_data import drawings, edit, massing, nlauthor, qto

SF = 10.7639                                                   # square feet in a square meter
brief = json.loads(pathlib.Path(sys.argv[1]).read_text())      # lot, zoning, money, and what to draw
name, out = brief["name"], pathlib.Path(sys.argv[1]).stem

size = massing.compute_massing(brief["zoning"])                # 1. what fits on the lot?
massing.generate_ifc(size, f"{out}.ifc", name, **brief["draw"])                        # 2. build the model
steps = []
for words in brief["say"]:                                     # 3. change it in plain English
    answer = nlauthor.interpret(words, {"active_storey": brief["level"]})
    if answer["needs_clarification"]:
        print(f'NOT DONE: "{words}". {answer["needs_clarification"]}')
    steps += answer["plan"]
if steps:
    edit.apply_recipes(f"{out}.ifc", steps, f"{out}.ifc")

model = ifcopenshell.open(f"{out}.ifc")                        # 4. read it back, the way anybody would
parts = {}
for row in qto.takeoff(model):
    parts[row["ifc_class"][3:]] = parts.get(row["ifc_class"][3:], 0) + 1
homes = sum(1 for s in model.by_type("IfcSpace") if "Unit" in (s.Name or ""))
area = size["buildable_gfa_m2"] * SF                           # 5. a first price, before anybody falls in love
cost = area * brief["cost_per_sf"] * 1.25 + brief["land"]      # 25% for soft cost and contingency. A guess
income = area * 0.82 * brief["net_rent_per_sf"]
views = [{"kind": "plan", "elevation": 0, "title": "PLAN Level 1"}, {"kind": "section", "axis": "x", "offset": 0.1, "title": "SECTION"},
         {"kind": "elevation", "direction": "north", "title": "NORTH"}, {"kind": "elevation", "direction": "east", "title": "EAST"}]
pathlib.Path(f"{out}.svg").write_text(drawings.sheet(model, views, {"project": name}))                   # 6. draw it

print(f"{name}: {size['floors']} floor{'s' if size['floors'] > 1 else ''}, {area:,.0f} sq ft. What stops it from being bigger: {size['binding_constraint']}")
if size["units"]:
    print(f"  Zoning math says {size['units']} homes. The model fits {homes}. Believe the model")
print("  " + ", ".join(f"{n} {kind}" for kind, n in sorted(parts.items(), key=lambda p: -p[1])[:6]))
print(f"  Costs ${cost / 1e6:.1f} million, earns {income / cost:.1%} on cost. Wrote {out}.ifc and {out}.svg")
