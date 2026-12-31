# takeoff.py - the same garage we did by hand, so we can see who made the mistake
import math
L, W = 50, 30                                      # outside, in feet
FOOT_W, FOOT_D, WALL_T, WALL_H, SLAB = 2.0, 1.0, 8 / 12, 3.0, 5 / 12
around = 2 * (L + W) - 4 * WALL_T                  # down the middle of the wall, so corners aren't counted twice
yards = {"footing": around * FOOT_W * FOOT_D / 27, "wall": around * WALL_T * WALL_H / 27,
         "slab": (L - 2 * WALL_T) * (W - 2 * WALL_T) * SLAB / 27}
order = sum(yards.values()) * 1.05                 # 5 percent for spill, uneven ground and the bottom of the truck
forms = around * 2 * (FOOT_D + WALL_H)             # both faces, footing and wall, square feet
hours = {"form and strip": forms / 8, "place and finish": order / 1.6, "bars and mesh": 26}     # our own past rates
RATE, CONCRETE, STEEL, FORM = 78, 185, 2_900, 1.90 # dollars: an hour with burden, a yard, the lot, a square foot
labor = sum(hours.values()) * RATE
material = math.ceil(order) * CONCRETE + STEEL + forms * FORM
for part, y in yards.items():
    print(f"{part:18}{y:6.1f} yards")
print(f"{'order':18}{math.ceil(order):6} yards, {forms:,.0f} sq ft of forms, {sum(hours.values()):.0f} hours")
direct = labor + material
price = direct * 1.10 * 1.08                       # 10 percent to run the job, then 8 percent for risk and profit
print(f"labor ${labor:,.0f} + material ${material:,.0f} = ${direct:,.0f}. Our price ${price:,.0f}, or ${price / (L * W):.2f} a square foot")
