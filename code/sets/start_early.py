# start_early.py - dig before the drawings are done, or wait? Made-up numbers
MONTHS, A_MONTH = 3, 420_000          # time saved, and what a month costs: interest, taxes, rent you didn't collect
EXTRA, REDO = 250_000, 1_800_000      # drawing it in pieces, and tearing out footings if the design moves

for chance in (0.10, 0.30, 0.60):
    ahead = MONTHS * A_MONTH - EXTRA - chance * REDO
    print(f"{chance:.0%} chance the design moves: start early and you're {'ahead' if ahead > 0 else 'behind'} "
          f"by ${abs(ahead):,.0f}")
print(f"It stops paying at {(MONTHS * A_MONTH - EXTRA) / REDO:.0%}")
