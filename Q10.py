# Question 10: Write a program to swap two variables without using a temporary variable.

first_num = 15
second_num = 40

print("Before swapping:")
print("first_num =", first_num, ", second_num =", second_num)

# Swapping without a temporary variable using tuple unpacking
first_num, second_num = second_num, first_num

print("After swapping:")
print("first_num =", first_num, ", second_num =", second_num)
