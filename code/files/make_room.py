# make_room.py - put the restaurant back together: JSON in, IFC out.   pip install ifcopenshell
import json, pathlib, numpy, ifcopenshell
import ifcopenshell.api.project, ifcopenshell.api.root, ifcopenshell.api.unit, ifcopenshell.api.context
import ifcopenshell.api.aggregate, ifcopenshell.api.spatial, ifcopenshell.api.geometry, ifcopenshell.api.feature
import ifcopenshell.api.pset
from ifcopenshell.api import run
here = pathlib.Path(__file__).parent
room = json.loads((here.parent / "room" / "room.json").read_text())
W, D, H, T = room["wide"], room["deep"], room["ceiling"], 0.5                     # feet

m = run("project.create_file")
project = run("root.create_entity", m, ifc_class="IfcProject", name=room["name"])
run("unit.assign_unit", m, units=[run("unit.add_conversion_based_unit", m, name="foot")])
body = run("context.add_context", m, context_type="Model")
site, building, floor = (run("root.create_entity", m, ifc_class=c, name=n) for c, n in
                         [("IfcSite", "Lot 1"), ("IfcBuilding", room["name"]), ("IfcBuildingStorey", "Ground")])
for whole, part in [(project, site), (site, building), (building, floor)]:
    run("aggregate.assign_object", m, products=[part], relating_object=whole)

def put(kind, name, x, y, z, size, turn=0, type=None, on=floor):
    """One part: what it is, what it's called, where it stands, how big it is, which way it faces."""
    part = run("root.create_entity", m, ifc_class=kind, name=name, predefined_type=type)
    shape = run("geometry.add_wall_representation", m, context=body, length=size[0] * FT, height=size[2] * FT,
                thickness=size[1] * FT)
    run("geometry.assign_representation", m, product=part, representation=shape)
    place = numpy.eye(4)
    place[:2, :2] = [[0, -1], [1, 0]] if turn else [[1, 0], [0, 1]]
    place[:3, 3] = x, y, z
    run("geometry.edit_object_placement", m, product=part, matrix=place, is_si=False)
    if on: run("spatial.assign_container", m, products=[part], relating_structure=on)
    return part
FT = 0.3048                                                                       # this shape tool thinks in meters

south = put("IfcWall", "South wall", 0, -T, 0, (W, T, H))
north = put("IfcWall", "North wall", 0, D, 0, (W, T, H))
west = put("IfcWall", "West wall", 0, 0, 0, (D, T, H), turn=1)
east = put("IfcWall", "East wall", W + T, 0, 0, (D, T, H), turn=1)
for d in room["doors"]:
    wide, side = d["clear"] / 12, d["x"] == W
    x, y = (W + T, d["y"] - wide / 2) if side else (d["x"] - wide / 2, -T)
    hole = put("IfcOpeningElement", "Hole for " + d["name"], x, y, 0, (wide, T, 7), turn=side, on=None)
    run("feature.add_feature", m, feature=hole, element=east if side else south)  # the wall now has a hole in it
    door = put("IfcDoor", d["name"], x, y, 0, (wide, 0.15, 7), turn=side)
    door.OverallWidth, door.OverallHeight = wide, 7.0
    run("feature.add_filling", m, opening=hole, element=door)                     # and the door fills that hole
    facts = run("pset.add_pset", m, product=door, name="Pset_DoorCommon")
    run("pset.edit_pset", m, pset=facts, properties={"FireExit": d["name"] != "Patio door"})
for i, (x, y, w, d) in enumerate(room["tables"], 1): put("IfcFurniture", f"Table row {i}", x, y, 0, (w, d, 2.5), type="TABLE")
s = room["soffit"]; low = s["below_ceiling"] / 12
put("IfcCovering", "Soffit", s["from"], 0, H - low, (s["to"] - s["from"], D, low), type="CEILING")
for i, (x, y) in enumerate(room["sprinklers"], 1):
    put("IfcFireSuppressionTerminal", f"Head {i}", x - .1, y - .1, H - .17, (.2, .2, .17), type="SPRINKLER")
for i, (x, y) in enumerate(room["smoke_detectors"], 1):
    put("IfcSensor", f"Smoke {i}", x - .2, y - .2, H - .2, (.4, .4, .2), type="SMOKESENSOR")
m.write(str(here / "room.ifc"))

again = ifcopenshell.open(str(here / "room.ifc"))                                  # now read it back, cold
counts = {k: len(again.by_type(k)) for k in ("IfcWall", "IfcDoor", "IfcFurniture", "IfcFireSuppressionTerminal", "IfcSensor")}
print("In the file:", counts)
print("Same as the JSON:", list(counts.values()) == [4] + [len(room[k]) for k in ("doors", "tables", "sprinklers", "smoke_detectors")])
