from math import isqrt

PRIME_LIMIT = 100_000_000
TARGET_COUNT = 50


def prime_sieve(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for prime in range(2, isqrt(limit) + 1):
        if sieve[prime]:
            start = prime * prime
            sieve[start::prime] = b"\x00" * len(range(start, limit + 1, prime))
    return sieve


def main():
    # A reversal can be larger than the original square, but has at most as many digits.
    max_reversed_square = 10 ** len(str(PRIME_LIMIT**2)) - 1
    sieve = prime_sieve(isqrt(max_reversed_square))
    primes = (prime for prime in range(2, PRIME_LIMIT + 1) if sieve[prime])
    matches = []
    palindromes = []
    for prime in primes:
        square = prime * prime
        reversed_square = int(str(square)[::-1])
        if square == reversed_square:
            palindromes.append(square)
            continue

        reversed_root = isqrt(reversed_square)
        if reversed_root * reversed_root == reversed_square and sieve[reversed_root]:
            matches.append(square)
            if len(matches) == TARGET_COUNT:
                break

    print(f"Sum of {len(matches)} matches: {sum(matches)}")
    if len(matches) < TARGET_COUNT:
        print(f"Stopped at prime limit {PRIME_LIMIT:,} before finding {TARGET_COUNT} matches.")


if __name__ == "__main__":
    main()
