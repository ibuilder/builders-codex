# crew_care.py - restrooms and rest: what the law asks for, what's decent, and what cheap really costs
import math
RATE = 95                                     # dollars an hour, with burden
def legal(people):                            # OSHA 1926.51: (toilets, urinals), the least you can do
    if people <= 20:
        return 1, 0
    sets = math.ceil(people / (50 if people >= 200 else 40))
    return sets, sets
def decent(people):                           # my target: one clean toilet for every ten people
    return math.ceil(people / 10)

print("People   law: toilets + urinals   decent: toilets")
for people in (20, 73, 135, 310):
    seats, urinals = legal(people)
    print(f"{people:6}{seats:16} + {urinals}{decent(people):19}")

people, trips, extra = 135, 2, 4              # two trips a day, four extra minutes because they're far away
hours = people * trips * extra / 60
print(f"\nToilets four minutes too far: {hours:.0f} hours a day, ${hours * RATE:,.0f} a day, ${hours * RATE * 21:,.0f} a month")

def longest_stretch(day):                     # hours of work between rests
    clock = lambda t: int(t.split(":")[0]) + int(t.split(":")[1]) / 60
    return max(clock(b) - clock(a) for a, b in day)
good = [("7:00", "9:00"), ("9:15", "11:30"), ("12:00", "13:45"), ("14:00", "15:30")]
bad = [("7:00", "12:00"), ("12:20", "17:30")]
print(f"Longest stretch without a rest: good day {longest_stretch(good):.2f} hours, bad day {longest_stretch(bad):.2f} hours")
