# true_hour.py - what does a foot of pipe cost? The wage is only the start. Every number here is made up
crews = {"Crew A": dict(wage=52, benefits=31, burden=0.24, feet=9.0, redo=0.02),
         "Crew B": dict(wage=36, benefits=9, burden=0.26, feet=5.4, redo=0.05)}
def cost(wage, benefits, burden, feet, redo):
    hour = wage * (1 + burden) + benefits          # taxes and insurance ride on the wage
    return hour, hour / (feet * (1 - redo))
for name, c in crews.items():
    hour, foot = cost(**c)
    print(f"{name}: ${c['wage']} on the check, ${hour:.2f} an hour, {c['feet']} feet an hour, ${foot:.2f} a foot")
a, b = crews["Crew A"], crews["Crew B"]
even = cost(**a)[0] / cost(**b)[1] / (1 - a["redo"])
print(f"Crew A costs {cost(**a)[0] / cost(**b)[0] - 1:.0%} more an hour. It has to put in {even:.1f} feet an hour to tie")
