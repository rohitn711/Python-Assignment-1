# Question 27: Write a program to demonstrate the use of int(), float() and str() functions.

# Using int()
str_num = "120"
float_num = 9.8
print("int('120'):", int(str_num), "| Type:", type(int(str_num)))
print("int(9.8):", int(float_num), "| Type:", type(int(float_num)))

# Using float()
int_val = 45
str_decimal = "3.75"
print("float(45):", float(int_val), "| Type:", type(float(int_val)))
print("float('3.75'):", float(str_decimal), "| Type:", type(float(str_decimal)))

# Using str()
score = 99
pi_approx = 3.14
print("str(99):", repr(str(score)), "| Type:", type(str(score)))
print("str(3.14):", repr(str(pi_approx)), "| Type:", type(str(pi_approx)))
