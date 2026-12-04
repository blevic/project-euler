from math import isqrt
from time import perf_counter

start = perf_counter()
N = 10**8

sieve = bytearray(b'\x01') * N
sieve[:2] = b'\x00\x00'

for p in range(2, isqrt(N - 1) + 1):
    if sieve[p]:
        sieve[p*p::p] = b'\x00' * len(range(p*p, N, p))

def s(p):
    return (9 * (((p % 24) * p - 1) // 24)) % p

total = sum(s(p) for p in range(5, N) if sieve[p])

print(f"Result: {total}")
print(f"Runtime: {perf_counter() - start:.3f} seconds")