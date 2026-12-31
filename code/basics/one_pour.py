# one_pour.py - the whole alphabet of code, on one slab
import math                                       # borrow a tool somebody else made

# 1. Variables: a name on a bucket
length, width = 60, 40                            # whole numbers (feet)
thick = 0.5                                       # a decimal (feet)
place = "Level 2"                                 # words, always in quotes
permit_signed = True                              # a Boolean: True or False, nothing else

# 2. Math
yards = length * width * thick / 27               # 27 cubic feet in a cubic yard
order = yards * 1.05                              # 5% extra
trucks = math.ceil(order / 10)                    # round UP. Nobody sends half a truck
print(f"{place}: {yards:.1f} yards, order {order:.1f}, {trucks} trucks")

# 3. Booleans: questions with a yes or no answer
temperature, wind, rain = 38, 12, False
warm_enough = temperature >= 40
calm = wind < 25
print("Warm enough?", warm_enough, "| Calm?", calm, "| Pour?", permit_signed and warm_enough and calm and not rain)

# 4. If, else if, else: a fork in the road
if not permit_signed:
    plan = "Stop. No permit, no pour"
elif rain or not calm:
    plan = "Wait for the weather"
elif not warm_enough:
    plan = "Call about cold-weather concrete, blankets and heat"
else:
    plan = "Pour it"
print("Plan:", plan)

# 5. A list, and a loop that walks it
cylinders = [4150, 4020, 3890, 4310]              # test results, psi
for strength in cylinders:
    print(strength, "ok" if strength >= 4000 else "LOW, call the engineer")
print("Average", sum(cylinders) / len(cylinders))

# 6. A dictionary: look it up by name
rates = {"laborer": 62, "finisher": 78, "foreman": 91}
print("Finisher costs", rates["finisher"], "an hour")

# 7. A function: teach it once, use it forever
def crew_cost(people, hours):
    total = 0
    for trade, count in people.items():
        total = total + rates[trade] * count * hours
    return total

print("Crew for the day:", crew_cost({"laborer": 4, "finisher": 3, "foreman": 1}, 8))
