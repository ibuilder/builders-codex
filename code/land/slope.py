# slope.py - a piece of land as a grid of heights. How steep is it, and how much dirt has to move? Made-up site
CELL = 50                                                 # feet between points
LAND = [[112, 111, 109, 106, 104],                        # feet above sea level, one number for each point
        [110, 109, 107, 104, 102],
        [107, 106, 104, 101,  99],
        [104, 103, 101,  98,  96]]
SWELL, TRUCK = 1.25, 16                                   # dug dirt fluffs up 25%. Loose cubic yards in a truck

heights = [h for row in LAND for h in row]
fall = LAND[0][0] - LAND[-1][-1]
long_way = CELL * ((len(LAND[0]) - 1) ** 2 + (len(LAND) - 1) ** 2) ** 0.5
print(f"Falls {fall} feet corner to corner. That's a {fall / long_way:.1%} slope")

def move(pad):                                            # each point stands for one cell of ground around it
    cut = sum(max(0, h - pad) for h in heights) * CELL ** 2 / 27
    fill = sum(max(0, pad - h) for h in heights) * CELL ** 2 / 27
    return cut, fill

for pad in (100, 104, 108):
    cut, fill = move(pad)
    extra = cut - fill
    way = "haul away" if extra > 0 else "bring in"
    print(f"Flat pad at {pad} feet: dig {cut:6,.0f} yards, fill {fill:6,.0f}, {way} {abs(extra):6,.0f}, "
          f"{abs(extra) * SWELL / TRUCK:5,.0f} trucks")
best = min((abs(move(p / 10)[0] - move(p / 10)[1]), p / 10) for p in range(960, 1121))[1]
print(f"The dirt balances at about {best} feet, and almost nothing leaves the site")
