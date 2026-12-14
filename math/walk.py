"""Run python3 walk.py. Predict the two columns before you run it."""
from math import sqrt
from random import Random
from statistics import pstdev

rng = Random(17)
print("steps    final spread    sum of squared steps")
for n in (4, 16, 64, 256, 1024):
    step = 1 / sqrt(n)
    # Each set bit represents a head. Each remaining bit represents a tail.
    ends = [(2 * rng.getrandbits(n).bit_count() - n) * step for _ in range(10000)]
    print(f"{n:5}    {pstdev(ends):12.3f}    {n * step**2:20.3f}")
