from time import perf_counter
from math import isqrt

t = perf_counter()

N = 10**12

repunits_set = set()

for b in range(2, isqrt(N) + 1):
    r = b**2 + b + 1
    while r < N:
        repunits_set.add(r)
        r = r * b + 1

result = 1 + sum(n for n in repunits_set)
print(result)

print(f"N = {N:e}, Time = {perf_counter() - t:.4f} s")