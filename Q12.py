# Question 12: Write a program to calculate the area and circumference of a circle.

import math

try:
    radius = float(input("Enter the radius of the circle: "))

    if radius < 0:
        print("Radius cannot be negative.")
    else:
        area = math.pi * (radius ** 2)
        circumference = 2 * math.pi * radius
        print(f"Area of the circle: {area:.2f}")
        print(f"Circumference of the circle: {circumference:.2f}")
except ValueError:
    print("Invalid input! Please enter a numeric value.")
