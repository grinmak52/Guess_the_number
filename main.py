import random

lowest_num = 1
highest_num = 100
answer = random.randint(lowest_num,highest_num)
guesses = 0
is_running = True

print("Welcome to Guess Is Number")
print(f"Select a number between {lowest_num} and {highest_num}")

while is_running:

    guess = input("Guess a number: ")

    if guess.isdigit():
        guess = int(guess)
        guesses += 1

        if guess < lowest_num or guess > highest_num:
            print(f"That number is out of range. Try again.")
            print(f"Please select a number between {lowest_num} and {highest_num}")
        elif guess < answer:
            print(f"Your guess is too low. Try again.")
        elif guess > answer:
            print(f"Your guess is too high. Try again.")
        else:
            print(f"Your guess is correct! Answer: {answer}")
            print(f"You have {guesses} guesses left")
            is_running = False

    else:
        print("Invalid guess.")
        print(f"Please select a number between {lowest_num} and {highest_num}")