# combinations.py
# Computes "n choose k" using the efficient formula.

n_str = input("Enter integer n (total items): ")
k_str = input("Enter integer k (items to choose): ")

n = int(n_str)
k = int(k_str)

# --- Compute Numerator: n * (n-1) * ... * (n-k+1) ---
numerator = 1
current_multiplier_n = n
loop_count = 0

# The loop runs k times [cite: 83]
while loop_count < k:
    numerator = numerator * current_multiplier_n
    current_multiplier_n = current_multiplier_n - 1
    loop_count = loop_count + 1

# --- Compute Denominator: k! ---
denominator = 1
current_multiplier_k = k

# Factorial calculation for k!
while current_multiplier_k > 1:
    denominator = denominator * current_multiplier_k
    current_multiplier_k = current_multiplier_k - 1

# --- Compute and Display Result ---
# Use integer division [cite: 81]
combinations = numerator // denominator

print(f"{n} choose {k} is: {combinations}")