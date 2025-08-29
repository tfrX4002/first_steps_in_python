# for number in range(3):
#     print("Hello student", number + 1)


successful = True
for number in range(3):
    print("Attempt")
    if successful:
        print("Successful")
        break
else:
    print("Attempted 3 times and fail")
