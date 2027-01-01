# dumpster.py - how much stayed out of the landfill, the way LEED v5 counts it. Made-up tickets, in tons
tickets = [("Concrete, crushed", 410, "sorted"), ("Steel", 62, "sorted"), ("Cardboard", 9, "sorted"),
           ("Mixed dumpster", 240, "mixed"), ("Trash", 55, "landfill")]
MIXED = 0.35                                  # what a mixed load counts for if the recycler can't prove more
total = sum(tons for _, tons, _ in tickets)
sorted_out = sum(tons for _, tons, kind in tickets if kind == "sorted")
mixed = sum(tons for _, tons, kind in tickets if kind == "mixed")
def score(rate):
    kept = sorted_out + mixed * rate
    share, clean = kept / total, sorted_out / kept
    points = 2 if share >= 0.75 and clean >= 0.25 else 1 if share >= 0.50 and clean >= 0.10 else 0
    return share, points
for label, rate in (("No proof from the recycler", MIXED), ("Recycler proves 80%", 0.80)):
    share, points = score(rate)
    print(f"{label:28} {share:4.0%} kept out of the landfill, {points} point{'s' * (points != 1)}")
