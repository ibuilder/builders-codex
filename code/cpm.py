# cpm.py - find the critical path of a small job
tasks = {
    # name: (working days, [what must finish first])
    "Excavate":        (5,  []),
    "Footings":        (8,  ["Excavate"]),
    "Underground MEP": (6,  ["Excavate"]),
    "Slab on grade":   (4,  ["Footings", "Underground MEP"]),
    "Steel":           (15, ["Slab on grade"]),
    "Roof":            (7,  ["Steel"]),
    "Rough-in":        (12, ["Steel"]),
    "Drywall":         (10, ["Roof", "Rough-in"]),
}

# Forward pass: how early can each task finish?
early_finish = {}
for name, (days, before) in tasks.items():
    early_start = max([early_finish[b] for b in before], default=0)
    early_finish[name] = early_start + days

job_length = max(early_finish.values())

# Backward pass: how late can each task finish without moving the end date?
late_finish = {name: job_length for name in tasks}
for name in reversed(list(tasks)):
    days, before = tasks[name]
    for b in before:
        late_finish[b] = min(late_finish[b], late_finish[name] - days)

print(f"Job length: {job_length} working days")
for name in tasks:
    total_float = late_finish[name] - early_finish[name]
    flag = "CRITICAL" if total_float == 0 else f"{total_float} days float"
    print(f"{name:16} finishes day {early_finish[name]:3}   {flag}")
