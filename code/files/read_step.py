# read_step.py - open an IFC file with nothing but Python. No BIM software, no library. Run make_room.py first
import json, pathlib, re
text = (pathlib.Path(__file__).parent / "room.ifc").read_text()
lines = {n: (kind, inside) for n, kind, inside in re.findall(r"^#(\d+)=(\w+)\((.*)\);", text, re.M)}
print(f"{len(lines)} numbered lines. This one is a door:")
number = next(n for n, (kind, _) in lines.items() if kind == "IFCDOOR")
kind, inside = lines[number]
print(f"  #{number}={kind}({inside})")

print("Follow the numbers to find out where it stands:")
def follow(n, wanted, deep=1):
    kind, inside = lines[n]
    if kind not in wanted: return
    print(f"  {'   ' * deep}#{n} {kind} {inside}")
    for child in re.findall(r"#(\d+)", inside): follow(child, wanted, deep + 1)
for n in re.findall(r"#(\d+)", inside): follow(n, ("IFCLOCALPLACEMENT", "IFCAXIS2PLACEMENT3D", "IFCCARTESIANPOINT"))

names = ["GlobalId", "OwnerHistory", "Name", "Description", "ObjectType", "ObjectPlacement", "Representation", "Tag",
         "OverallHeight", "OverallWidth"]                    # the rule book says what order they come in
def plain(v): return v.strip("'") if "'" in v else float(v) if re.match(r"-?\d", v) else v
values = [plain(v) for v in inside.split(",")]
door = {"type": "IfcDoor"} | {k: v for k, v in zip(names, values) if v != "$" and "#" not in str(v)}
print("The same door in JSON, where every value carries its name:")
print(json.dumps(door, indent=2))
