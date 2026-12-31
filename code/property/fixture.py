# fixture.py - does it stay with the building? Ask the three questions, then ask the lease
things = [  # name, how hard is it to take out (0-2), made for this building (0-2), meant to stay (0-2), tenant's trade tool?
    ("Boiler",                 2, 2, 2, False),
    ("Pizza oven, by tenant",  2, 1, 0, True),
    ("Custom built-in shelves", 1, 2, 2, False),
    ("Refrigerator on a plug", 0, 0, 0, False),
    ("Chandelier",             1, 1, 1, False)]

for name, stuck, fits, stays, trade in things:
    if trade:
        answer = "tenant's, if it comes out before the lease ends"
    elif stays == 2 and stuck + fits >= 2:
        answer = "fixture. It goes with the building"
    elif stays == 0 and stuck == 0:
        answer = "personal property. It can leave"
    else:
        answer = "an argument. Write it in the contract"
    print(f"{name:25} {answer}")
