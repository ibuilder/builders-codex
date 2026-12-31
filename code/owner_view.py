# owner_view.py - the builder's cost report, and what it does to the owner's return. Millions, made up
from development import cash_flows, irr, total_cost, senior_loan, senior_rate, eb5_loan, eb5_rate

report = [  # line, budget, signed so far, spent, still to buy or settle
    ("Foundations",      7.5,  7.8,  7.8, 0.0),
    ("Structure",       15.5, 15.7, 13.5, 0.2),
    ("Facade",           8.0,  8.6,  2.0, 0.4),
    ("MEPSFT",          14.5, 14.7,  3.1, 1.0),
    ("Finishes",         6.0,  0.0,  0.0, 6.6),
    ("Site costs, fee", 10.5, 10.5,  4.7, 0.3)]
JAR = 3.1    # contingency on the hard cost
print(f"{'':18}{'budget':>8}{'signed':>8}{'spent':>8}{'to go':>8}{'forecast':>10}{'over':>7}")
over = 0
for line, budget, signed, spent, to_go in report:
    forecast = signed + to_go                              # not spent + to go. You owe what you signed
    over += forecast - budget
    print(f"{line:18}{budget:8.1f}{signed:8.1f}{spent:8.1f}{to_go:8.1f}{forecast:10.1f}{forecast - budget:7.1f}")
short = max(0, over - JAR)
print(f"Over by {over:.1f}. The jar holds {JAR}. The owner needs {short:.1f} more\n")

def npv(rate, flows): return sum(f / (1 + rate) ** y for y, f in enumerate(flows))
def late(flows, cost): return flows[:3] + [-cost] + flows[3:]     # a year with no income
interest = senior_loan * senior_rate + eb5_loan * eb5_rate

plan = cash_flows()
cost = cash_flows(cost=total_cost + short * 1e6)
year = [late(plan[0], 0), late(plan[1], interest)]
for name, (deal, owner) in {"As planned": plan, "Short, on time": cost, "On budget, a year late": year}.items():
    print(f"{name:24}deal NPV at 8% ${npv(0.08, deal) / 1e6:.1f}M  IRR {irr(deal):5.1%}   owner's IRR {irr(owner):5.1%}")
