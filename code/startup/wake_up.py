# wake_up.py - what can we safely start next, and what's holding up the rest?
needs = {  # system: what has to be proven first
    "Switchgear tested":          [],
    "Utility release":            ["Switchgear tested"],
    "Permanent power":            ["Utility release"],
    "Pipes flushed and filled":   [],
    "Controls talking":           ["Permanent power"],
    "Pumps running":              ["Permanent power", "Pipes flushed and filled"],
    "Fans running":               ["Permanent power", "Ducts clean, filters in"],
    "Ducts clean, filters in":    [],
    "Air and water balanced":     ["Fans running", "Pumps running", "Controls talking"],
    "Functional tests passed":    ["Air and water balanced"],
    "Fire alarm accepted":        ["Permanent power", "Fans running"],
    "Pull-the-plug test":         ["Functional tests passed", "Fire alarm accepted", "Generator load test"],
    "Generator load test":        ["Switchgear tested"]}
done = {"Switchgear tested", "Utility release", "Permanent power", "Ducts clean, filters in", "Generator load test"}

for name, first in needs.items():
    if name in done:
        continue
    missing = [n for n in first if n not in done]
    print(f"{name:26} {'START IT' if not missing else 'wait for: ' + ', '.join(missing)}")
