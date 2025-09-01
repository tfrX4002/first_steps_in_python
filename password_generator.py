import random
import string


def generate_password(min_length, use_digits=True, use_special=True):
    letters = string.ascii_letters
    digits = string.digits
    special = string.punctuation

    characters = letters
    if use_digits:
        characters += digits
    if use_special:
        characters += special

    password = ""
    meets_criteria = False
    has_number = False
    has_special = False

    while not meets_criteria or len(password) < min_length:
        new_char = random.choice(characters)
        password += new_char

        if new_char in digits:
            has_number = True
        elif new_char in special:
            has_special = True

        meets_criteria = True
        if use_digits:
            meets_criteria = has_number
        if use_special:
            meets_criteria = meets_criteria and has_special

    return password


min_length = int(input("Enter minimum password length:"))
has_number = input(
    "Do you want to include numbers (yes/no)? : ").lower() == "yes"
has_special = input(
    "Do you want to include special characters (yes/no)? : ").lower() == "yes"
password = generate_password(min_length, has_number, has_special)
print("The generated password is: ", password)
