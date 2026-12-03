# Question 48: Write a program to demonstrate the use of print() with multiple variables and formatted output.

name = "Vikram"
age = 20
cgpa = 8.956

# 1. Printing multiple variables separated by spaces
print("Student:", name, "Age:", age, "CGPA:", cgpa)

# 2. Using sep parameter
print("2026", "12", "03", sep="-")

# 3. Using f-string formatting
print(f"Formatted (f-string): {name} is {age} years old with a CGPA of {cgpa:.2f}.")

# 4. Using str.format()
print("Formatted (.format()): Name = {}, Age = {}, CGPA = {:.2f}".format(name, age, cgpa))
