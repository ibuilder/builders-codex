# records.py - one small engine runs every form on the job. The forms are only descriptions
FORMS = {
    "RFI": {"start": "Draft", "moves": {
        ("Draft", "submit"): ("Open", "Contractor", None), ("Open", "answer"): ("Answered", "Architect", "answer"),
        ("Answered", "close"): ("Closed", "Contractor", None), ("Answered", "reopen"): ("Open", "Contractor", None)}},
    "Submittal": {"start": "Draft", "moves": {
        ("Draft", "submit"): ("GC review", "Subcontractor", None), ("GC review", "forward"): ("Architect review", "Contractor", "stamp"),
        ("Architect review", "return"): ("Returned", "Architect", "decision"),
        ("Returned", "resubmit"): ("Draft", "Subcontractor", None), ("Returned", "close"): ("Closed", "Contractor", None)}},
    "Change order": {"start": "Draft", "moves": {
        ("Draft", "submit"): ("With owner", "Contractor", "price"), ("With owner", "approve"): ("Approved", "Owner", None),
        ("With owner", "reject"): ("Draft", "Owner", "reason"), ("Approved", "sign"): ("Signed", "Contractor", None)}}}

class Record:
    def __init__(self, form, title):
        self.form, self.title, self.state, self.blanks, self.history = form, title, FORMS[form]["start"], {}, []
    def move(self, who, action, **blanks):
        rule = FORMS[self.form]["moves"].get((self.state, action))
        if not rule:
            return print(f"  NO   {who} can't {action} it while it's {self.state}")
        to, party, needs = rule
        if who != party:
            return print(f"  NO   {who} can't {action} it. That's the {party}'s move")
        if needs and not blanks.get(needs):
            return print(f"  NO   fill in the {needs} first")
        self.history.append((who, action, self.state, to))
        self.state = to
        self.blanks.update(blanks)                 # saved only after every check passes
        print(f"  ok   {who} did: {action}. Now {to}")

print("RFI-014, the duct hits the beam")
rfi = Record("RFI", "Duct hits beam at C-4")
rfi.move("Contractor", "submit")
rfi.move("Contractor", "answer", answer="We'll just cut the beam")
rfi.move("Architect", "answer")
rfi.move("Architect", "answer", answer="Drop the duct 4 inches. Lower the ceiling to match")
rfi.move("Contractor", "close")
print("CO-007, lower the ceiling")
co = Record("Change order", "Lower ceiling, corridor 3")
co.move("Contractor", "submit", price=18_400)
co.move("Contractor", "sign")
co.move("Owner", "approve")
co.move("Contractor", "sign")
print(f"  {len(rfi.history) + len(co.history)} moves on the record, each with a name")
