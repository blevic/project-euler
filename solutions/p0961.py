N = 18

states = [False] * (2**N)
states[0] = False
states[1] = True

total = 9

for i in range(2, 2**N):

    # Convert integer to binary string
    digits = bin(i)[2:]

    # Evaluate every possible move
    for j in range(len(digits)):

        # Remove digit at position j
        new_digits = digits[:j] + digits[j+1:]

        # Convert remaining binary string to integer
        new_i = int(new_digits, 2) if new_digits else 0

        # Check whether the opponent loses
        if not states[new_i]:
            states[i] = True
            break

    # Count corresponding decimal integers
    if states[i]:
        total += 9**digits.count('1')

print(total)
