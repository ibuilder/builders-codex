# first_ifc.py - make a one-room building, then ask it questions
import ifcopenshell
import ifcopenshell.api.aggregate, ifcopenshell.api.project, ifcopenshell.api.root
import ifcopenshell.api.spatial, ifcopenshell.api.unit, ifcopenshell.api.context
import ifcopenshell.api.geometry
import ifcopenshell.util.element

model = ifcopenshell.api.project.create_file()
project = ifcopenshell.api.root.create_entity(model, ifc_class="IfcProject", name="Codex")
metre = ifcopenshell.api.unit.add_si_unit(model, unit_type="LENGTHUNIT")
ifcopenshell.api.unit.assign_unit(model, units=[metre])
body = ifcopenshell.api.context.add_context(model, context_type="Model")

site = ifcopenshell.api.root.create_entity(model, ifc_class="IfcSite", name="Lot 1")
building = ifcopenshell.api.root.create_entity(model, ifc_class="IfcBuilding", name="Job trailer")
floor = ifcopenshell.api.root.create_entity(model, ifc_class="IfcBuildingStorey", name="Ground")
ifcopenshell.api.aggregate.assign_object(model, products=[site], relating_object=project)
ifcopenshell.api.aggregate.assign_object(model, products=[building], relating_object=site)
ifcopenshell.api.aggregate.assign_object(model, products=[floor], relating_object=building)

for name, length in [("North", 12.0), ("South", 12.0), ("East", 6.0), ("West", 6.0)]:
    wall = ifcopenshell.api.root.create_entity(model, ifc_class="IfcWall", name=name)
    shape = ifcopenshell.api.geometry.add_wall_representation(
        model, context=body, length=length, height=3.0, thickness=0.2)
    ifcopenshell.api.geometry.assign_representation(model, product=wall, representation=shape)
    ifcopenshell.api.spatial.assign_container(model, products=[wall], relating_structure=floor)

model.write("trailer.ifc")

# Now read it back, the way any other program would.
again = ifcopenshell.open("trailer.ifc")
for wall in again.by_type("IfcWall"):
    where = ifcopenshell.util.element.get_container(wall).Name
    print(wall.GlobalId, wall.Name, "on", where)
print(len(again.by_type("IfcWall")), "walls")
