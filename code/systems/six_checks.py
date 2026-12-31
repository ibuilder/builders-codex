# six_checks.py - one honest first question for each system on one floor. Rules of thumb, not a design. Made-up floor
AREA, PEOPLE = 20_000, 130
print("M  Is there enough fresh air?")
fresh = PEOPLE * 5 + AREA * 0.06                                    # cubic feet a minute, a common office rule
print(f"   Needs {fresh:,.0f} cubic feet a minute from outside. The unit brings 2,100. {'Good' if 2_100 >= fresh else 'Short'}")

print("E  Will the panel carry it, and will the far end be bright?")
amps = 12_000 * 1.25 / (208 * 3 ** 0.5)                             # lights run all day, so count them at 125%
length, ohms_per_1000 = 210, 1.24                                   # feet, number 10 copper wire
drop = 1.732 * 12 * ohms_per_1000 * length / 1_000 / 208            # twelve amps on that circuit
print(f"   {amps:.0f} amps of lights. The far circuit loses {drop:.1%} of its voltage. Many designers stop at 3%")

print("P  Does the drain fall?")
run, slope, ceiling = 64, 0.25, 14                                  # feet, inches a foot, inches of space
print(f"   It falls {run * slope:.0f} inches over {run} feet. We have {ceiling}. {'Good' if run * slope <= ceiling else 'Move the riser or lower the ceiling'}")

print("S  How much water does the sprinkler want?")
water = 0.10 * 1_500 + 100                                          # light hazard, plus the hose
print(f"   About {water:.0f} gallons a minute, and at least {-(-AREA // 225)} heads")

print("T  Will the wire reach?")
farthest = 338                                                      # feet of real cable path, up, over and down
print(f"   Farthest desk is {farthest} feet of cable. The limit is 328. {'Good' if farthest <= 328 else 'Add a closet'}")
