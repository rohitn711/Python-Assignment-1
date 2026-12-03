# Question 17: Write a program to convert distance from kilometres to metres and centimetres.

try:
    kilometres = float(input("Enter distance in kilometres: "))

    if kilometres < 0:
        print("Distance cannot be negative.")
    else:
        metres = kilometres * 1000
        centimetres = kilometres * 100000
        print(f"{kilometres} km = {metres:.2f} metres")
        print(f"{kilometres} km = {centimetres:.2f} centimetres")
except ValueError:
    print("Invalid input! Please enter a numeric distance.")
