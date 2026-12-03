# Question 43: Write a program to demonstrate the use of input() to accept a student's name and display a welcome message.

student_name = input("Enter the student's name: ").strip()

if student_name:
    print(f"Welcome, {student_name}! Wishing you great success in Python programming.")
else:
    print("Welcome, Student! Wishing you great success in Python programming.")
