# password_checker.py
# Checks a password, allowing a maximum of 4 incorrect entries.

correct_password = "sloth"
max_attempts = 4

attempts_used = 0
access_granted = False

# Loop until access is granted or maximum attempts are reached
while attempts_used < max_attempts:
    user_input = input("Enter password: ")

    if user_input == correct_password:
        access_granted = True
        break
    else:
        attempts_used += 1

        if attempts_used < max_attempts:
            attempts_remaining = max_attempts - attempts_used
            print(f"Incorrect password. You have {attempts_remaining} attempt(s) remaining.")
        
# Display final result
if access_granted:
    print("Access granted.")
else:
    print("Your account has been locked for 24 hours.")