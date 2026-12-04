total = 0
for k in range(1, 10**7+1):
    r = pow(10, 10**7 - 1, k)
    total += (10*r) // k

print(total)