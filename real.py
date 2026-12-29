import random

print("=" * 40)
print("          THE NUMBER GAME")
print("=" * 40)

print("\nWelcome!")
print("The secret number is between 1 and 100.")

# Dice roll decides the number of attempts
attempts = random.randint(2, 6)

print("\nRolling the dice...")
print("You got:", attempts)
print("You have", attempts, "attempts to find the secret number!")

# Generate secret number
secret_number = random.randint(1, 100)

# Function to check prime number
def is_prime(number):
    if number < 2:
        return False

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False

    return True


# Prepare mathematical clues
digit_sum = sum(int(digit) for digit in str(secret_number))

is_square = int(secret_number ** 0.5) ** 2 == secret_number

if secret_number == 1:
    prime_clue = "The number is neither prime nor composite."
elif is_prime(secret_number):
    prime_clue = "The number is PRIME."
else:
    prime_clue = "The number is COMPOSITE."

hint_list = [
    "The number is " + ("EVEN." if secret_number % 2 == 0 else "ODD."),
    "The number is " + ("DIVISIBLE by 3." if secret_number % 3 == 0 else "NOT divisible by 3."),
    "The number is " + ("DIVISIBLE by 4." if secret_number % 4 == 0 else "NOT divisible by 4."),
    "The number is " + ("DIVISIBLE by 5." if secret_number % 5 == 0 else "NOT divisible by 5."),
    "The number is " + ("DIVISIBLE by 7." if secret_number % 7 == 0 else "NOT divisible by 7."),
    prime_clue,
    "The number is " + ("a PERFECT SQUARE." if is_square else "NOT a perfect square."),
    "The sum of the digits is " + str(digit_sum) + "."
]

# Shuffle clues so they appear in random order
random.shuffle(hint_list)

used_attempts = 0
hints_given = 0
guessed_numbers = []
won = False

# Main game loop
while used_attempts < attempts:

    print("\n" + "-" * 40)
    print("Attempts remaining:", attempts - used_attempts)

    choice = input("\nEnter your guess: ").strip()

    # Check for invalid input
    try:
        guess = int(choice)

    except ValueError:
        print("\nINVALID DATA!")
        print("Hint: Please enter a whole number between 1 and 100.")
        continue

    # Check number range
    if guess < 1 or guess > 100:
        print("\nOUT OF RANGE!")
        print("Hint: Choose a number between 1 and 100.")
        continue

    # Check repeated guesses
    if guess in guessed_numbers:
        print("\nREPEATED GUESS!")
        print("Hint: You have already tried this number.")
        print("Try a different number.")
        continue

    # Count valid guesses
    used_attempts += 1
    guessed_numbers.append(guess)

    # Check answer
    if guess == secret_number:

        print("\n" + "=" * 40)
        print("Congratulations! You found the secret number!")
        won = True
        break

    else:
        print("\nINCORRECT GUESS!")

        if used_attempts < attempts:
         # Directional hint
          if secret_number > guess:
            print("\nThe secret number is LARGER than your guess")
          else:
            print("\nThe secret number is SMALLER than your guess")
          print(hint_list[hints_given])
          hints_given += 1
          print("\nKeep investigating!!!!")
        else:
            print("\nNo attempts remaining.")


# Game over
if not won:
    print("\n" + "=" * 40)
    print("             GAME OVER!")
    print("=" * 40)
    print("The secret number was:", secret_number)

print("=" * 40)
print("        THANK YOU FOR PLAYING!")
print("=" * 40)
