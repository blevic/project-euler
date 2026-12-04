from time import perf_counter

t = perf_counter()

LIMIT = 10**9
primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]


def count_hamming(n, start_index):
    count = 1

    for i in range(start_index, len(primes)):
        p = primes[i]

        new_n = n * p

        if new_n > LIMIT:
            break

        count += count_hamming(new_n, i)

    return count


result = count_hamming(1, 0)
print(result)


print(f"Time = {perf_counter() - t:.4f} s")
