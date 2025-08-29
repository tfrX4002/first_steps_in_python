import random

# number_to_guess = random.randint(1, 100)
# while True:
#     num = int(input("Enter a number between 1 and 100: "))
#     if num < number_to_guess:
#         print("Too low!")
#     elif num > number_to_guess:
#         print("Too high!")
#     else:
#         print("Congratulations! You've guessed the number.")
#         break

number_to_guess = random.randint(1, 100)
while True:
    try:
        guess = int(input("Enter an integer between 1 and 100: "))

        if guess > number_to_guess:
            print("Too high!")
        elif guess < number_to_guess:
            print("Too low!")
        else:
            print("Congratulations! You guesses the number.")
            break
    except ValueError:
        print("Error!! please enter a valid integer")
