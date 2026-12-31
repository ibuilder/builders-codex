# plumb.py - is the steel straight enough, and will the glass still fit? Inches
LIMIT = 1 / 500                                 # AISC 303, how far a column piece may lean
PIECE = 28 * 12                                 # two stories to a piece
SLOT = 1.0                                      # how far our curtain wall bracket can slide, from the shop drawing
survey = {"A1": [0.25, 0.30, 0.20], "A2": [0.40, 0.55, 0.60], "A3": [0.10, 0.80, 0.10]}   # lean in each piece
print(f"Each piece may lean {PIECE * LIMIT:.2f} in")
for column, leans in survey.items():
    total = sum(leans)
    steep = [i + 1 for i, x in enumerate(leans) if x > PIECE * LIMIT]
    say = f"piece {steep[0]} is out, call the erector" if steep else "every piece passes"
    if total > SLOT:
        say += f", but the top is {total:.2f} in out and the bracket only slides {SLOT}"
    print(f"{column}: {say}")
