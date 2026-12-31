# quantum.py - pretend to be a tiny quantum computer (3 qubits, 8 answers at once)
import math

def valid(plan):
    """Eight ways to order three crews. Only number 5 doesn't clash."""
    return plan == 5

plans = 8
wave = [1 / math.sqrt(plans)] * plans         # start as every answer at once, all equal

def show(label):
    print(f"{label:16}", "  ".join(f"{w * w:4.0%}" for w in wave))

print("Chance of seeing  " + "     ".join(str(p) for p in range(plans)))
show("At the start")
for step in (1, 2):
    wave = [-w if valid(p) else w for p, w in enumerate(wave)]     # mark the good one
    middle = sum(wave) / plans
    wave = [2 * middle - w for w in wave]                          # flip everyone around the average
    show(f"After step {step}")

print("\nWays to order a crew list:")
for crews in (3, 10, 20):
    print(f"  {crews:2} crews  {math.factorial(crews):,}")
