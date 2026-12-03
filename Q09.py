# Question 9: Write a program to swap two variables using a temporary variable.

first_num = 10
second_num = 25

print("Before swapping:")
print("first_num =", first_num, ", second_num =", second_num)

# Swapping using a temporary variable
temp = first_num
first_num = second_num
second_num = temp

print("After swapping:")
print("first_num =", first_num, ", second_num =", second_num)
