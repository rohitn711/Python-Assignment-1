# Question 5: Write a program to demonstrate the use of valid and invalid Python identifiers.

# Valid identifiers: start with a letter or underscore, followed by letters, digits, or underscores.
student_name = "Riya"
_age = 20
marks2 = 95
MAX_SCORE = 100

print("Valid identifier examples:")
print("student_name =", student_name)
print("_age =", _age)
print("marks2 =", marks2)
print("MAX_SCORE =", MAX_SCORE)

# Invalid identifier examples (cannot actually be declared directly without a SyntaxError):
# 1. 2fast = 10          -> Cannot start with a digit
# 2. student-name = "A"  -> Hyphens (-) are not allowed
# 3. class = "CS"        -> Cannot use Python reserved keywords
# 4. total$ = 50         -> Special characters like $ are not allowed

print("\nChecking identifiers safely using str.isidentifier() and compile():")
test_names = ["student_name", "_age", "2fast", "student-name", "class", "total$"]

for name in test_names:
    try:
        compile(f"{name} = 1", "<string>", "exec")
        is_valid_syntax = True
    except SyntaxError:
        is_valid_syntax = False

    print(f"'{name:12}' -> isidentifier(): {str(name.isidentifier()):5} | valid assignment syntax: {is_valid_syntax}")
