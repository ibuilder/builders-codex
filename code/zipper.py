# zipper.py - take out one column and see what the neighbors do
# A teaching toy. It is not a structural analysis.
def collapse(columns, load, strength, first):
    carrying = [load] * columns
    down, wave = set(), [first]
    while wave:
        down.update(wave)
        for c in wave:
            left = next((i for i in range(c - 1, -1, -1) if i not in down), None)
            right = next((i for i in range(c + 1, columns) if i not in down), None)
            takers = [i for i in (left, right) if i is not None]
            for i in takers:
                carrying[i] += carrying[c] / len(takers)
            carrying[c] = 0
        wave = [i for i in range(columns) if i not in down and carrying[i] > strength]
        print("   " + " ".join("." if i in down else "|" for i in range(columns)))
    return len(down)

for name, strength in (("Thin margin", 140), ("Real margin", 200)):
    print(f"{name}: each column carries 100 and can hold {strength}")
    lost = collapse(columns=9, load=100, strength=strength, first=4)
    print(f"   {lost} of 9 columns lost\n")
