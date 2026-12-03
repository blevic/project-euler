from array import array
from time import perf_counter
from math import isqrt

start = perf_counter()
N = 10**7

divisors = array('H', [0]) * (N + 1)

for d in range(1, isqrt(N) + 1):
    divisors[d*d] += 1
    for n in range(d*d + d, N + 1, d):
        divisors[n] += 2

result = sum(divisors[n] == divisors[n + 1] for n in range(2, N))

print(f"Result: {result}")
print(f"Runtime: {perf_counter() - start:.2f} seconds")