# model_fit.py - will a free AI model fit, and how fast could it be?
# The computer reads the working part of the model from memory once for every word it writes.
models = {  # name: (download in GB, GB really read for each word)
    "qwen3.5:4b": (4.0, 4.0), "qwen3.5:9b": (7.6, 7.6),
    "gpt-oss:20b": (14.0, 14.0 * 3.6 / 21),      # only 3.6 of its 21 billion parts wake up at a time
}
machines = {  # name: (memory in GB, GB it can read in a second)
    "Old office PC, 16 GB": (16, 40), "Newer laptop, 32 GB": (32, 80), "Used PC + 12 GB card": (12, 360),
}
LEAVE = 3                                         # GB for the conversation and the computer itself
for machine, (memory, speed) in machines.items():
    print(machine)
    for model, (size, read) in models.items():
        if size + LEAVE > memory:
            print(f"  {model:12} doesn't fit")
        else:
            print(f"  {model:12} fits, at most {speed / read:3.0f} pieces of a word a second")
