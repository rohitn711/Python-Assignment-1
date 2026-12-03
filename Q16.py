# Question 16: Write a program to convert temperature from Celsius to Fahrenheit.

try:
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9 / 5) + 32
    print(f"{celsius:.2f}°C is equal to {fahrenheit:.2f}°F")
except ValueError:
    print("Invalid input! Please enter a numeric temperature.")
