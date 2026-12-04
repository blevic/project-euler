from time import perf_counter
from math import isqrt

N = 20_000_000
M = 15_000_000

def primes_up_to(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    for prime in range(2, isqrt(limit) + 1):
        if sieve[prime]:
            start = prime * prime
            sieve[start::prime] = b"\x00" * len(range(start, limit + 1, prime))
    return [prime for prime in range(2, limit + 1) if sieve[prime]]

def legendres_formula(n, p):
    count = 0
    power = p
    while power <= n:
        count += n // power
        power *= p
    return count


def main():
    t = perf_counter()

    sum_of_terms = 0
    for p in primes_up_to(N):
        sum_of_terms += p * (legendres_formula(N, p) - legendres_formula(M, p) - legendres_formula(N - M, p))

    print(sum_of_terms)
    print(f"Time = {perf_counter() - t:.4f} s")


if __name__ == "__main__":
    main()
