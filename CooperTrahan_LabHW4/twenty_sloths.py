# twenty_sloths.py
# Implements the "Twenty Sloths" casino game.

import random # Required for random.randint [cite: 106]

# --- Constants ---
MIN_BET = 10.00
MAX_SLOTHS = 20
STARTING_SLOTHS = 1

# --- Bet Input Validation (at least $10.00)  ---
print("Welcome to TWENTY SLOTHS, good luck!")

bet_amount = 0.0
while bet_amount < MIN_BET:
    bet_str = input("Enter amount to bet: ")
    bet_amount = float(bet_str) # Assume correct data type [cite: 105]

    if bet_amount < MIN_BET:
        print(f"Bet must be at least ${MIN_BET:.2f}, try again: ", end="")
        bet_amount = 0.0 # Keep loop running

# --- Game Logic ---
current_sloths = STARTING_SLOTHS
game_over = False

while not game_over:
    # Check if a move went over 20
    if current_sloths >= MAX_SLOTHS:
        game_over = True
        break

    # Display menu
    print(f"\nCurrent sloths: {current_sloths}")
    print("1. Get 1-8 more sloths") # [cite: 92]
    print("2. Get 4-7 more sloths") # [cite: 93]
    print("3. Hold") # [cite: 94]

    # Choice Input Validation (1, 2, or 3) 
    player_choice = 0
    while not (player_choice >= 1 and player_choice <= 3):
        choice_str = input("Enter your choice (1, 2, or 3): ")
        player_choice = int(choice_str) # Assume correct data type [cite: 105]

        if not (player_choice >= 1 and player_choice <= 3):
            print("Invalid choice. Let's try that again...")
            # Re-display the menu before asking again
            print(f"\nCurrent sloths: {current_sloths}")
            print("1. Get 1-8 more sloths")
            print("2. Get 4-7 more sloths")
            print("3. Hold")


    # Process Choice
    if player_choice == 1:
        # Get 1-8 more sloths [cite: 92]
        sloths_added = random.randint(1, 8)
        print(f"Adding {sloths_added}...")
        current_sloths = current_sloths + sloths_added
    elif player_choice == 2:
        # Get 4-7 more sloths [cite: 93]
        sloths_added = random.randint(4, 7)
        print(f"Adding {sloths_added}...")
        current_sloths = current_sloths + sloths_added
    elif player_choice == 3:
        # Hold[cite: 94]. Game ends[cite: 95].
        print(f"Holding at {current_sloths}...")
        game_over = True

# --- Game End / Winnings Calculation ---

winnings_multiplier = 0.0
message = ""

# Determine the final outcome based on the table [cite: 97]
if current_sloths <= 14:
    winnings_multiplier = 0.0
    message = "Oh no, you went too low!"
elif current_sloths == 15:
    winnings_multiplier = 0.25
elif current_sloths == 16:
    winnings_multiplier = 0.50
elif current_sloths == 17:
    winnings_multiplier = 1.00
elif current_sloths == 18:
    winnings_multiplier = 1.25
elif current_sloths == 19:
    winnings_multiplier = 1.50
elif current_sloths == 20:
    winnings_multiplier = 2.00
    message = "Amazing, you're at exactly 20 sloths!"
elif current_sloths >= 21:
    winnings_multiplier = 0.0
    message = f"Oh no, you're at {current_sloths} sloths!"

# Calculate final winnings (rounded to two decimal places [cite: 103])
total_winnings = bet_amount * winnings_multiplier

# Determine Win/Loss/Breakeven status [cite: 102]
status_message = ""
if total_winnings > bet_amount:
    status_message = "Amazing, you gained money! :)"
elif total_winnings == bet_amount:
    status_message = "Congrats, you broke even."
else:
    # Includes losing the entire bet (multiplier 0.0) or a partial loss
    status_message = "Congrats, you lost money : ("

# Display Results
if message:
    print(message)

print(f"You won ${total_winnings:.2f}. {status_message}")