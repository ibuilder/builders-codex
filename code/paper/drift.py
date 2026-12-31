# drift.py - one door, drawn five times by hand, and once in a model
sheets = {"A-101 floor plan": 36, "A-301 elevation": 36, "A-601 door schedule": 36, "S-201 framing opening": 38, "Hardware submittal": 36}
FRAME = 2                                          # the framed opening is 2 inches wider than the door

# The owner wants a wider door. The architect fixes the sheets he remembers
new = 42
for sheet in ("A-101 floor plan", "A-601 door schedule"):
    sheets[sheet] = new
print("DRAWN BY HAND")
for sheet, inches in sheets.items():
    right = new + (FRAME if "opening" in sheet else 0)
    print(f"  {sheet:24} {inches} in   {'ok' if inches == right else 'WRONG, and nobody knows yet'}")

# The same door in a model. The sheets don't store a size. They ask for it
door = {"id": "D-104", "width": 36}
views = {"A-101 floor plan": lambda d: d["width"], "A-301 elevation": lambda d: d["width"], "A-601 door schedule": lambda d: d["width"],
         "S-201 framing opening": lambda d: d["width"] + FRAME, "Hardware submittal": lambda d: d["width"]}
door["width"] = new
print("DRAWN FROM ONE MODEL")
for sheet, look in views.items():
    print(f"  {sheet:24} {look(door)} in   ok")
