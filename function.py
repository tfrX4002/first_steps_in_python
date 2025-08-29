# def greet(first_name, last_name):
#     print(f"Hello {first_name} {last_name}")
#     print("Welcome to my city")


# greet("Marshall", "Ryan")
# greet("Fred", "Mex")


# def greet(name):
#     print(f"Hi {name}")


# greet("Sam")


# def get_greeting(name):
#     return f"Hi {name}"


# message = get_greeting("Toor")
# print(message)
# file = open("content.txt", "w")
# file.write(message)


# def increment(number, by=1):
#     return number + by


# print(increment(2, 7))


def multiply(*numbers):
    total = 1
    for number in numbers:
        total *= number
        print(number)
    # print(total)
    return total


print(multiply(1, 2, 3, 4))
