# Question 42: Write a program to demonstrate the use of the id() function for different variables.

num1 = 10
num2 = 20
text = "Python"
alias_text = text

print("Value of num1:", num1, "| id(num1):", id(num1))
print("Value of num2:", num2, "| id(num2):", id(num2))
print("Value of text:", text, "| id(text):", id(text))
print("Value of alias_text:", alias_text, "| id(alias_text):", id(alias_text))
print("text and alias_text refer to the same object:", id(text) == id(alias_text))
