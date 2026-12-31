# set_check.py - before the crew builds from a sheet: is it the right one, and is it the one we priced?
priced  = {"S-101": 0, "S-201": 0, "A-201": 0, "A-501": 0, "E-301": 0}          # sheet and revision in the contract
current = {"S-101": (0, "Issued for construction"), "S-201": (2, "Issued for construction"),
           "A-201": (1, "Issued for construction"), "A-501": (1, "90% CD"),
           "A-502": (0, "Issued for construction"), "E-301": (0, "Issued for construction")}
field   = {"S-101": 0, "S-201": 2, "A-201": 0, "A-501": 1, "A-502": 0, "E-301": 0}   # what's on the tablet

for sheet, (rev, stamp) in current.items():
    notes = []
    if stamp != "Issued for construction":
        notes.append(f"STOP. It says {stamp}. Nobody has told us to build it")
    elif field.get(sheet) != rev:
        notes.append(f"STOP. The crew has revision {field.get(sheet)}, and this is {rev}")
    if sheet not in priced:
        notes.append("new since we signed. Price it")
    elif priced[sheet] != rev:
        notes.append("changed since we signed. Read the clouds, then ask who pays")
    print(f"{sheet}  rev {rev}  " + "\n              ".join(notes or ["build it"]))
