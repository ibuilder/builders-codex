# bad_day.py - break one thing at a time and see what the job does
job = {  # name: (days, [what must finish first])
    "Switchgear made": (120, []), "Structure": (90, []), "Close in": (45, ["Structure"]),
    "Rough-in": (50, ["Structure"]), "Power on": (10, ["Switchgear made", "Rough-in"]),
    "Finishes": (60, ["Close in", "Rough-in"]), "Test and inspect": (25, ["Power on", "Finishes"]),
}
def finish(job):
    end = {}
    for name, (days, before) in job.items():
        end[name] = max([end[b] for b in before], default=0) + days
    return max(end.values())

plan = finish(job)
print(f"Plan: {plan} days\n")
for story, name, extra in [("Switchgear eight weeks late", "Switchgear made", 40), ("Crane down a week", "Structure", 5),
                           ("Water gets in, redo a floor", "Close in", 15), ("Fire alarm fails first test", "Test and inspect", 10),
                           ("Switchgear sixteen weeks late", "Switchgear made", 80)]:
    broken = dict(job)
    days, before = job[name]
    broken[name] = (days + extra, before)
    print(f"{story:32} job slips {finish(broken) - plan:3} days")
