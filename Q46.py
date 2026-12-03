# Question 46: Write a program to accept five subject marks from the user and display their total.

try:
    sub1 = float(input("Enter marks for Subject 1: "))
    sub2 = float(input("Enter marks for Subject 2: "))
    sub3 = float(input("Enter marks for Subject 3: "))
    sub4 = float(input("Enter marks for Subject 4: "))
    sub5 = float(input("Enter marks for Subject 5: "))

    total_marks = sub1 + sub2 + sub3 + sub4 + sub5
    print(f"Total marks of the five subjects: {total_marks:.2f}")
except ValueError:
    print("Invalid input! Please enter numeric marks.")
