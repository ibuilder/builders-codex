# battery.py - can the fire alarm live through a blackout? Made-up panel
standby, ringing = 1.35, 6.8                                        # amps while it waits, amps with everything going
VOICE = True                                                        # does it talk, or only ring?
minutes = 15 if VOICE else 5
need = (standby * 24 + ringing * minutes / 60) * 1.20               # a day of waiting, then the alarm, then 20% more
print(f"A day of waiting takes {standby * 24:.1f} amp-hours. {minutes} minutes of alarm takes {ringing * minutes / 60:.1f}")
print(f"With the margin it needs {need:.0f} amp-hours")
for size in (33, 40, 55): print(f"  {size}: {'enough' if size >= need else 'too small'}")
