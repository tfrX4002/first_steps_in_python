import math

# string
major = "Computer Science and Technology"
print(len(major))  # return the number of character in this string(major)
print(major[0])  # return the first character of the string
print(major[-1])  # return the first character of the inverse of the string
print(major[0:3])  # return the three first character of the string
print(major[0:])   # copy of the original string
print(major[:3])  # return the three first character of the string

# \"
# \'
# \\
# \n
course = "  python \"programming\""
print(course.upper())
print(course.lower())
print(course.title())
print(course.rstrip())
print(course.find("ing"))  # return an index
print(course.replace("p", "T"))
print("pro" in course)  # return a boolean
print("ry" not in course)

first = "Fred"
last = "Ryan"
# full = first + " " + last
full = f"{first} {last}"
print(full)

message = """
Hello everybody, 

I'm Ryan and I'm an international student in China

"""


# number
x = 1
x = 2.3
x = 1 + 2j  # a + bi
print(1 + 2)
print(3 - 4)
print(6 * 5)
print(9 / 8)
print(10 // 3)
print(4 % 9)
print(4 ** 4)
x = 10
x += 4

print(round(4.6))   # round to the nearest whole number
print(abs(-3.5))  # change negative number to positive number
print(math.ceil(1.2))   # round up to the next integer


# Type Conversion
x = input("x: ")
# print(type(x))
y = int(x) + 1
print(f"x: {x}, y: {y}")
