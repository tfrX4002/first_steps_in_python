import string
import getpass


def check_pwd():
    password = getpass.getpass("Enter password: ")
    strength = 0
    remarks = ''
    lower_count = upper_count = num_count = wspace_count = special_count = 0

    for char in list(password):
        if char in string.ascii_lowercase:
            lower_count += 1
        elif char in string.ascii_uppercase:
            upper_count += 1
        elif char in string.digits:
            num_count += 1
        elif char == ' ':
            wspace_count += 1
        else:
            special_count += 1

    if lower_count > 0:
        strength += 1
    if upper_count > 0:
        strength += 1
    if num_count > 0:
        strength += 1
    if wspace_count == 0:
        strength += 1
    if special_count > 0:
        strength += 1

    if strength < 4:
        remarks = 'Weak password'
    elif strength == 4:
        remarks = 'Moderate password'
    else:
        remarks = 'Strong password'

    print(f"Password strength: {strength}/5")
    print(f"Remarks: {remarks}")


def ask_pwd(another_pwd=False):
    while True:
        choice = input("Do you want to check another password? (y/n): ")
        if choice.lower() == 'y':
            return True
        elif choice.lower() == 'n':
            return False
        else:
            print("Invalid choice, please enter 'y' or 'n'")


if __name__ == "__main__":
    print("*** Welcome to Password Strength Checker ***")
    while True:
        check_pwd()
        if not ask_pwd():
            print("Exiting Password Strength Checker. Goodbye!")
            break
