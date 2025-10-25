# factorials.py
# Computes the factorial of a non-negative integer n (n!).

n_str = input("Enter a non-negative integer n: ")
n = int(n_str)

# 0! is 1. The result starts at 1.
result = 1
multiplier = n

# Loop multiplies the result by n, n-1, n-2, ... down to 1
while multiplier > 1:
    result = result * multiplier
    multiplier = multiplier - 1

print(f"{n}! is: {result}")