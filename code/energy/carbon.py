# carbon.py - the carbon in the frame, before anybody turns on a light. Made-up building, average factors
KG = {"Concrete, 4,000 psi": 316 * 0.7646, "Concrete, 6,000 psi": 408 * 0.7646,     # kg in a cubic yard
      "Rebar": 854 * 0.9072, "Structural steel": 1080 * 0.9072}                     # kg in a short ton
frame = [("Mat and walls", "Concrete, 4,000 psi", 3_200), ("Slabs", "Concrete, 4,000 psi", 5_400),
         ("Columns", "Concrete, 6,000 psi", 900), ("Bars", "Rebar", 850), ("Roof and dunnage", "Structural steel", 120)]
total = sum(KG[what] * amount for _, what, amount in frame) / 1000
for name, what, amount in frame:
    tonnes = KG[what] * amount / 1000
    print(f"{name:18}{what:22}{amount:6,} {tonnes:7,.0f} tonnes  {'#' * round(tonnes / total * 40)}")
print(f"{'The frame':46} {total:7,.0f} tonnes")
save = sum(KG[w] * a for n, w, a in frame if n in ("Slabs", "Mat and walls")) * 0.25 / 1000
print(f"A mix with 25% less cement carbon in the mat, walls and slabs saves {save:,.0f} tonnes")
over = 180                                         # tonnes a year above the city's limit. Made up
print(f"And running it {over} tonnes a year over New York's limit costs ${over * 268:,} every year")
