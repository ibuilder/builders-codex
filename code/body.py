# body.py - sort a real building model into the parts of a body
import sys
from collections import Counter
import ifcopenshell

PARTS = {
    "Feet (foundations)":   ["IfcFooting", "IfcPile"],
    "Skeleton (structure)": ["IfcColumn", "IfcBeam", "IfcSlab", "IfcMember", "IfcReinforcingElement"],
    "Skin (facade, roof)":  ["IfcCurtainWall", "IfcRoof", "IfcWindow", "IfcCovering"],
    "Organs (MEPSFT)":      ["IfcDistributionElement"],
    "Muscle (architecture)": ["IfcWall", "IfcDoor", "IfcStair", "IfcRailing", "IfcFurnishingElement"],
}

model = ifcopenshell.open(sys.argv[1])
seen = set()
for part, classes in PARTS.items():
    count = Counter()
    for name in classes:
        for element in model.by_type(name):
            if element.id() not in seen:
                seen.add(element.id())
                count[element.is_a()] += 1
    detail = ", ".join(f"{n} {kind[3:]}" for kind, n in count.most_common(4))
    print(f"{part:22} {sum(count.values()):5}   {detail}")

rest = [e for e in model.by_type("IfcElement") if e.id() not in seen]
print(f"{'Not sorted':22} {len(rest):5}   {', '.join(sorted({e.is_a()[3:] for e in rest}))}")
