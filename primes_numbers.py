# from math import sqrt

# n = 29
# p_fl = 0

# if (n > 1):
#     for i in range(2, int(sqrt(n)) + 1):
#         if (n % i == 0):
#             p_fl = 1
#             break
#     if p_fl == 0:
#         print("Prime")
#     else:
#         print("Not prime")
# else:
#     print("False")


# num = 19

# for i in range(2, num):
#     if num % i == 0:
#         print("Not prime")
#         break
# else:
#     print("Prime")

# n = 8
# print(int(n**0.5))


# def is_prime(n):
#     if n <= 1:
#         return ("It's not a prime number")
#     for i in range(2, int(n**0.5)+1):
#         if n % i == 0:
#             return ("It's not a prime number")
#     return ("It's a prime number")


# print(is_prime(41))


num = int(input("Enter an integer: "))

if num <= 1:
    print(f"{num} is not prime.")
elif num > 1:
    for i in range(2, num):
        if num % i == 0:
            print(f"{num} is not prime.")
            print(f"{i} is the factor of {num}.")
            break
    else:
        print(f"{num} is prime.")
