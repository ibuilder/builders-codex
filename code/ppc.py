# ppc.py - did we do what we said we'd do?
from collections import Counter
# week, foreman, promise, kept?, reason if not
promises = [
    (1, "Steel", "Set bay 3", True, ""),            (1, "MEP", "Sleeves, floor 2", False, "Waiting on RFI"),
    (1, "Concrete", "Pour floor 2", False, "Work ahead not done"), (1, "Drywall", "Top track, floor 1", True, ""),
    (2, "Steel", "Set bay 4", True, ""),            (2, "MEP", "Sleeves, floor 2", True, ""),
    (2, "Concrete", "Pour floor 2", True, ""),      (2, "Drywall", "Frame floor 1", False, "Material late"),
    (3, "Steel", "Bolt bay 4", True, ""),           (3, "MEP", "Risers, floor 1", True, ""),
    (3, "Concrete", "Strip floor 2", True, ""),     (3, "Drywall", "Frame floor 1", True, ""),
]
for week in sorted({p[0] for p in promises}):
    kept = [p[3] for p in promises if p[0] == week]
    print(f"Week {week}: {sum(kept)} of {len(kept)} promises kept, {sum(kept) / len(kept):.0%}")
print("\nWhy we missed:")
for reason, times in Counter(p[4] for p in promises if not p[3]).most_common():
    print(f"  {times}  {reason}")
