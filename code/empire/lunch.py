# lunch.py - where do the kitchens go so nobody spends lunch in the hoist?
FLOORS = 85
def rides(kitchens):                            # floors each worker travels to the nearest lunch
    trips = [min(abs(f - k) for k in kitchens) for f in range(1, FLOORS + 1)]
    return sum(trips) / len(trips), max(trips)
choices = {"Street only": [1], "The five from 1930": [3, 9, 24, 47, 64],
           "Every five floors": list(range(3, FLOORS + 1, 5))}
for name, kitchens in choices.items():
    average, worst = rides(kitchens)
    print(f"{name:20} {len(kitchens):3} kitchens   average ride {average:4.1f} floors   worst {worst}")
men, wage, saved = 3439, 15 / 8, 0.5            # one day's count, $15 for 8 hours, half an hour (a guess)
print(f"Half an hour back for {men:,} people at ${wage:.2f} an hour: ${men * wage * saved:,.0f} a day, in 1930 money")
