# dumpster.py - how much stayed out of the landfill, the way LEED v5 counts it
tickets = [("Concrete", 410, "sorted"), ("Steel", 62, "sorted"),         # made up, in tons
           ("Cardboard", 9, "sorted"), ("Mixed", 240, "mixed"), ("Trash", 55, "landfill")]
MIXED = 0.35                 # what a mixed load counts for if nobody proves more
def tons(kind): return sum(t for _, t, k in tickets if k == kind)
def score(rate):
    kept = tons("sorted") + tons("mixed") * rate
    share, clean = kept / sum(t for _, t, _ in tickets), tons("sorted") / kept
    points = (share >= 0.50 and clean >= 0.10) + (share >= 0.75 and clean >= 0.25)
    return f"{share:.0%} kept out of the landfill, {points} point{'s' * (points != 1)}"
print("No proof from the recycler:", score(MIXED))
print("Recycler proves 80%:       ", score(0.80))
