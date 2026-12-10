import argparse

p = argparse.ArgumentParser()
p.add_argument("groups", type=int)
p.add_argument("slots", type=int)
p.add_argument("minutes", type=int)
a = p.parse_args()
if a.groups < 0 or a.slots <= 0 or a.minutes <= 0:
    p.error("groups must be nonnegative; slots and minutes must be positive")
print(((a.groups + a.slots - 1) // a.slots) * a.minutes)
