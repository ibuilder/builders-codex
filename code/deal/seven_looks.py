# seven_looks.py - one pro forma, opened seven times. Each time a guess turns into a fact. Made up, in millions
looks = [  # when, land, hard cost, soft cost, contingency, income a year after expenses, what changed
    ("1. Napkin",         6.0, 38.0,  9.0, 3.0, 4.30, "all guesses"),
    ("2. Land and soil",  6.0, 39.5,  9.0, 3.0, 4.30, "the borings hit soft clay"),
    ("3. City said yes",  6.0, 37.0,  9.6, 3.0, 4.05, "they took off a floor"),
    ("4. Drawings done",  6.0, 39.8,  9.8, 2.4, 4.05, "an estimator counted it"),
    ("5. Price signed",   5.0, 39.6,  9.8, 2.6, 4.05, "cheaper land, simpler lobby"),
    ("6. Half built",     5.0, 40.7, 10.1, 1.5, 4.05, "changes ate some contingency"),
    ("7. Leased",         5.0, 41.6, 10.6, 0.3, 4.22, "rents came in a little better"),
]
NEED = 0.070       # what we have to earn on cost, or we don't go
CAP  = 0.060       # what a buyer would pay for buildings like this one

print(f"{'look':<18}{'cost':>6}{'income':>8}{'on cost':>9}{'worth':>7}{'left over':>11}")
for name, land, hard, soft, extra, income, why in looks:
    cost  = land + hard + soft + extra
    worth = income / CAP
    earns = income / cost
    word  = "go" if earns >= NEED else "STOP AND TALK"
    print(f"{name:<18}{cost:>6.1f}{income:>8.2f}{earns:>9.2%}{worth:>7.1f}{worth - cost:>11.1f}  {word}: {why}")
