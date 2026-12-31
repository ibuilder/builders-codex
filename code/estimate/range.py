# range.py - one number is a guess wearing a tie. Build the job 20,000 times and look at the spread
import random
random.seed(1930)
# trade: (if it goes well, what we think, if it goes badly), thousands of dollars. Made up
job = {"Sitework": (380, 450, 900), "Concrete": (1_050, 1_150, 1_400), "Steel": (820, 880, 1_050),
       "Skin": (700, 760, 940), "Mechanical and electrical": (1_500, 1_640, 2_050), "Finishes": (640, 700, 860)}
plan = sum(likely for _, likely, _ in job.values())
runs = sorted(sum(random.triangular(low, high, likely) for low, likely, high in job.values()) for _ in range(20_000))
at = lambda share: runs[int(share * len(runs))]
print(f"Add up our best guesses:  ${plan:,}k")
print(f"Chance we finish under that: {sum(r <= plan for r in runs) / len(runs):.0%}")
for share in (0.5, 0.8, 0.95):
    print(f"Be right {share:.0%} of the time: ${at(share):,.0f}k, which is {at(share) / plan - 1:+.0%}")
swing = sorted(job, key=lambda t: job[t][0] - job[t][2])
print("Go find out more about:", ", then ".join(swing[:2]))
