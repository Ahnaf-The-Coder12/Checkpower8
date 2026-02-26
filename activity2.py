import math

n = int(input("Enter your number: "))

if n > 0 and (n & (n - 1)) == 0 and math.log2(n) % 3 == 0:
    print(f"Yes {n} is the power of 8")
else:
    print(f"No {n} is not a power of 8")