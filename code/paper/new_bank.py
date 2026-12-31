# new_bank.py - somebody emailed new bank details. Stop, and check them against our own file
OUR_FILE = {"Reliable Roofing": {"phone": "555-0142", "email": "reliableroofing.example"},
            "Ace Electric":     {"phone": "555-0177", "email": "aceelectric.example"}}
requests = [
    {"from": "Ace Electric", "email": "aceelectric.example", "called": "555-0177", "amount": 48_200},
    {"from": "Reliable Roofing", "email": "reliab1eroofing.example", "called": None, "amount": 212_000},
    {"from": "Reliable Roofing", "email": "reliableroofing.example", "called": "555-0199", "amount": 36_500}]

for r in requests:
    ours, stop = OUR_FILE[r["from"]], []
    if r["email"] != ours["email"]:
        stop.append("the email address isn't theirs")
    if r["called"] is None:
        stop.append("nobody called them")
    elif r["called"] != ours["phone"]:
        stop.append("you called the number in the email, not the one in our file")
    print(f"{r['from']:17} ${r['amount']:>8,}  {'HOLD: ' + '; '.join(stop) if stop else 'OK, two people sign'}")
