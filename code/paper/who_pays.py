# who_pays.py - one job, four contracts, three ways it can turn out. Made-up numbers, in millions
ESTIMATE, FEE = 10.0, 0.6
LUMP = ESTIMATE + FEE + 0.4                        # a fixed price, with some padding for the risk
GMP = 11.0                                         # the most the owner will pay
def lump_sum(cost):  return LUMP
def cost_plus(cost): return cost + 0.06 * cost     # the fee grows when the cost grows. Notice that
def fixed_fee(cost): return cost + FEE
def gmp(cost):                                     # cost plus a fee, with a ceiling, and savings split in half
    saved = max(0, GMP - cost - FEE)
    return min(GMP, cost + FEE) + saved / 2
print(f"{'':22}{'Goes well: 9.2':>25}{'As planned: 10.0':>25}{'Goes badly: 11.5':>25}")
for name, rule in {"Lump sum": lump_sum, "Cost plus 6%": cost_plus, "Cost plus fixed fee": fixed_fee, "GMP, savings split": gmp}.items():
    cells = [f"pays {rule(c):5.2f} keeps {rule(c) - c:5.2f}" for c in (9.2, 10.0, 11.5)]
    print(f"{name:22}" + "".join(f"{cell:>25}" for cell in cells))
print("\nThe owner pays. The contractor keeps what's left after the cost.")
