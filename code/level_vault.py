# level_vault.py - why Gothic arches are pointed: three spans, one height
HEIGHT = 6.708                                # meters every arch in the vault has to climb
for name, span in (("Along the wall", 6.0), ("Across the nave", 12.0), ("Corner to corner", 13.416)):
    half = span / 2
    radius = (half ** 2 + HEIGHT ** 2) / (2 * half)       # slide the two centers apart until it fits
    print(f"{name:17} span {span:4.1f} m   round arch stops at {half:.1f} m   pointed arch, radius {radius:.1f} m, reaches {HEIGHT:.1f} m")
