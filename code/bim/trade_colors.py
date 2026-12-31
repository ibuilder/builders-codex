# trade_colors.py - paint a model by trade, so everybody at the table sees the same thing
import ifcopenshell, sys
import ifcopenshell.api.project, ifcopenshell.api.root, ifcopenshell.api.unit, ifcopenshell.api.context
import ifcopenshell.api.geometry, ifcopenshell.api.style
COLORS = {"Fire protection": (255, 0, 0), "Plumbing": (255, 0, 255), "Duct": (0, 0, 255), "HVAC pipe": (0, 255, 0),
          "Electrical": (0, 255, 255), "Steel": (127, 0, 0), "No trade": (150, 150, 150)}     # one college district's chart
WORDS = {"sprinkler": "Fire protection", "sanitary": "Plumbing", "water": "Plumbing", "duct": "Duct", "chilled": "HVAC pipe",
         "conduit": "Electrical", "tray": "Electrical", "beam": "Steel", "column": "Steel"}
def trade(thing):                               # a real job reads the system. This reads the name, in this order
    name = (thing.Name or "").lower()
    return next((WORDS[w] for w in ("chilled", *WORDS) if w in name), "No trade")
def paint(model):
    styles, count = {}, {}
    for thing in model.by_type("IfcElement"):
        t = trade(thing)
        count.setdefault(t, []).append(thing.Name)
        if t not in styles:
            styles[t] = ifcopenshell.api.style.add_style(model, name=t)
            r, g, b = (c / 255 for c in COLORS[t])
            ifcopenshell.api.style.add_surface_style(model, style=styles[t], ifc_class="IfcSurfaceStyleShading",
                attributes={"SurfaceColour": {"Name": None, "Red": r, "Green": g, "Blue": b}, "Transparency": 0.0})
        for shape in (thing.Representation.Representations if thing.Representation else []):
            ifcopenshell.api.style.assign_representation_styles(model, shape_representation=shape, styles=[styles[t]])
    return count
def demo():                                     # a few made-up pieces, if you don't have a model handy
    m = ifcopenshell.api.project.create_file()
    ifcopenshell.api.root.create_entity(m, ifc_class="IfcProject", name="Color test")
    ifcopenshell.api.unit.assign_unit(m, units=[ifcopenshell.api.unit.add_si_unit(m, unit_type="LENGTHUNIT")])
    body = ifcopenshell.api.context.add_context(m, context_type="Model")
    for name in ("Supply duct 24x12", "Chilled water 4 in", "Sprinkler main", "Sanitary 4 in", "Cable tray", "Beam B12", "Thing 7"):
        part = ifcopenshell.api.root.create_entity(m, ifc_class="IfcBuildingElementProxy", name=name)
        shape = ifcopenshell.api.geometry.add_wall_representation(m, context=body, length=3, height=0.3, thickness=0.3)
        ifcopenshell.api.geometry.assign_representation(m, product=part, representation=shape)
    return m
model = ifcopenshell.open(sys.argv[1]) if len(sys.argv) > 1 else demo()
for t, names in paint(model).items():
    print(f"{t:16} {str(COLORS[t]):15} {len(names)}  {names[0]}")
model.write("by_trade.ifc")
