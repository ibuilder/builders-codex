# cleanouts.py - walk a drain and mark where the plumber's snake has to get in. IPC 708 numbers. Check your own code
drain = [                                       # feet of pipe, then the turn at the end of it, and the clear space there
    dict(feet=30, turn=90, clear=24), dict(feet=22, turn=90, clear=30), dict(feet=55, turn=45, clear=10),
    dict(feet=70, turn=90, clear=9),  dict(feet=35, turn=0, clear=40)]
SIZE = 6                                        # inches
need = 18 if SIZE <= 6 else 36                  # room in front of the opening, to work a rod
walked, last = 0, 0                             # start at the first cleanout, at the far end
print(f"{SIZE}-inch drain. Each cleanout needs {need} inches in front of it")
for piece in drain:
    while walked + piece["feet"] - last > 100:
        last += 100
        print(f"  {last:3} feet: a straight run got to 100 feet")
    walked += piece["feet"]
    if piece["turn"] > 45 and (last == 0 or walked - last > 40):
        last = walked
        ok = "good" if piece["clear"] >= need else f"only {piece['clear']} inches. Move the pipe or the duct now, on the screen"
        print(f"  {walked:3} feet: a {piece['turn']} degree turn. {ok}")
    elif piece["turn"] > 45:
        print(f"  {walked:3} feet: another turn, but the last cleanout is {walked - last} feet back and serves it")
