# powers.py
# Computes a^b using repeated multiplication.

a_str = input("Enter integer a: ")
b_str = input("Enter integer b: ")

a = int(a_str)
b = int(b_str)


result = 1

# Loop b times to multiply 'result' by 'a' repeatedly [cite: 34, 37, 38]
current_iteration = 0
while current_iteration < b:
    result = result * a
    current_iteration = current_iteration + 1

print(f"{a} to the power of {b} is: {result}")