# gate.py - one gate, one unloading spot. Who waits, and for how long?
OPEN = 7 * 60                                                   # 7:00, in minutes
clock = lambda m: f"{int(m) // 60}:{int(m) % 60:02d}"
loads = [("Rebar", "7:00", 45), ("Drywall", "7:00", 60), ("Ductwork", "7:15", 40), ("Dumpster swap", "7:30", 15),
         ("Glass", "8:00", 75), ("Stone", "8:00", 50)]          # what, when the driver was told, minutes to unload

def minutes(t): h, m = t.split(":"); return int(h) * 60 + int(m)
def run(jobs, name):
    free, waited = OPEN, 0
    print(name)
    for what, at, unload in sorted(jobs, key=lambda j: minutes(j[1])):
        start = max(free, minutes(at)); wait = start - minutes(at); waited += wait
        print(f"  {what:14} here {at:>5}  starts {clock(start):>5}  {'waits ' + str(wait) + ' minutes in the street' if wait else ''}")
        free = start + unload
    print(f"  {waited / 60:.1f} truck hours in the street, gate clear at {clock(free)}\n")

run(loads, "Everybody told \"first thing\"")
free, booked = OPEN, []
for what, at, unload in sorted(loads, key=lambda j: j[2]):      # shortest first, with ten minutes between
    booked.append((what, clock(free), unload)); free += unload + 10
run(booked, "Everybody given a time")
