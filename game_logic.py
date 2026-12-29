import random


class NumberGuessingGame:
    """Original NUMBER QUEST rules, kept separate from the Pygame interface."""

    def __init__(self):
        self.reset()

    def reset(self):
        self.secret_number = random.randint(1, 100)
        # The dice screen displays this exact value after its animation.
        self.attempts = random.randint(2, 6)
        self.used_attempts = 0
        self.hints_given = 0
        self.guessed_numbers = []
        self.won = False
        self.finished = False
        self.hint_list = self.create_hints()
        random.shuffle(self.hint_list)

    def is_prime(self, number):
        if number < 2:
            return False
        for i in range(2, int(number ** 0.5) + 1):
            if number % i == 0:
                return False
        return True

    def create_hints(self):
        number = self.secret_number
        digit_sum = sum(int(digit) for digit in str(number))
        is_square = int(number ** 0.5) ** 2 == number

        if number == 1:
            prime_clue = "The number is neither prime nor composite."
        elif self.is_prime(number):
            prime_clue = "The number is PRIME."
        else:
            prime_clue = "The number is COMPOSITE."

        return [
            "The number is " + ("EVEN." if number % 2 == 0 else "ODD."),
            "The number is " + ("DIVISIBLE by 3." if number % 3 == 0 else "NOT divisible by 3."),
            "The number is " + ("DIVISIBLE by 4." if number % 4 == 0 else "NOT divisible by 4."),
            "The number is " + ("DIVISIBLE by 5." if number % 5 == 0 else "NOT divisible by 5."),
            "The number is " + ("DIVISIBLE by 7." if number % 7 == 0 else "NOT divisible by 7."),
            prime_clue,
            "The number is " + ("a PERFECT SQUARE." if is_square else "NOT a perfect square."),
            "The sum of the digits is " + str(digit_sum) + "."
        ]

    def check_guess(self, choice):
        try:
            guess = int(choice.strip())
        except (ValueError, AttributeError):
            return "invalid", "Please enter a whole number between 1 and 100."

        if guess < 1 or guess > 100:
            return "range", "Choose a number between 1 and 100."
        if guess in self.guessed_numbers:
            return "repeat", "You have already tried this number."

        self.used_attempts += 1
        self.guessed_numbers.append(guess)

        if guess == self.secret_number:
            self.won = True
            self.finished = True
            return "won", "Congratulations! You found the secret number!"

        # No clue is revealed after the final incorrect guess.
        if self.used_attempts >= self.attempts:
            self.finished = True
            return "lost", "No attempts remaining. The vault remains locked."

        direction = (
            "The secret number is HIGHER than your guess."
            if self.secret_number > guess
            else "The secret number is LOWER than your guess."
        )
        hint = self.hint_list[self.hints_given]
        self.hints_given += 1
        return "incorrect", direction + "\n" + hint
