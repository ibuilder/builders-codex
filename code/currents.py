# currents.py - why Edison lost: push the same power one mile at different voltages
POWER = 100_000                               # watts, about a thousand of Edison's lamps
OHMS_PER_MILE = 0.28                          # thick copper wire, out and back
print("  volts       amps    lost in the wire")
for volts in (110, 1_000, 11_000, 345_000):
    amps = POWER / volts                      # push harder and you need less flow
    dropped = amps * OHMS_PER_MILE            # the wire eats some of the push
    lost = amps * amps * OHMS_PER_MILE        # and turns it into heat
    if dropped >= volts:
        print(f"{volts:>7,} {amps:>10,.1f}    all of it. Nothing arrives")
    else:
        print(f"{volts:>7,} {amps:>10,.1f}    {lost / POWER:.4%}")
