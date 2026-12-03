# Question 49: Write a program to demonstrate the difference between integer and floating-point values.

int_val = 10
float_val = 10.0

print("int_val =", int_val, "| Type:", type(int_val))
print("float_val =", float_val, "| Type:", type(float_val))

# Division difference: / always produces a float, // performs floor division
print("7 / 2  =", 7 / 2, "| Type:", type(7 / 2))
print("7 // 2 =", 7 // 2, "| Type:", type(7 // 2))

# Precision difference: integers have exact precision; floats use binary floating-point approximation
print("Integer addition 1 + 2 =", 1 + 2)
print("Float addition 0.1 + 0.2 =", 0.1 + 0.2)
