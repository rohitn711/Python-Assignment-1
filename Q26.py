# Question 26: Write a program to accept a number as a string and convert it into an integer.

number_str = input("Enter an integer number: ")
print("Input received as string:", repr(number_str), "| Type:", type(number_str))

try:
    number_int = int(number_str)
    print("Converted to integer:", number_int, "| Type:", type(number_int))
except ValueError:
    print("Invalid input! The entered string could not be converted to an integer.")
