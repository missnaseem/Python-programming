"""
========================================================
                PYTHON F-STRING - NOTES
========================================================

Topic:
- What is f-string
- Why f-string is used
- Basic Syntax
- Variables inside f-string
- Expressions inside f-string
- Formatting numbers
- Common mistakes
- Exam points

--------------------------------------------------------
"""

# =========================
# WHAT IS AN F-STRING?
# =========================

# f-string = formatted string
# Used to print variables inside string easily
# Introduced in Python 3.6+

# Syntax:
# f"string {variable}"


# =========================
# BASIC EXAMPLE
# =========================

name = "Naseem"
age = 18

print(f"My name is {name} and my age is {age}")


# =========================
# MULTIPLE VARIABLES
# =========================

job = "Developer"
location = "India"
salary = 50000

print(f"JOB: {job}, LOCATION: {location}, SALARY: {salary}")


# =========================
# EXPRESSIONS INSIDE F-STRING
# =========================

a = 10
b = 5

print(f"Sum = {a + b}")
print(f"Product = {a * b}")
print(f"Division = {a / b}")


# =========================
# FUNCTION CALL INSIDE F-STRING
# =========================

name = "python"

print(f"Uppercase: {name.upper()}")
print(f"Length: {len(name)}")


# =========================
# NUMBER FORMATTING
# =========================

price = 99.56789

print(f"Price: {price}")          # normal
print(f"Price: {price:.2f}")      # 2 decimal places
print(f"Price: {price:.1f}")      # 1 decimal place


# =========================
# INTEGER FORMATTING
# =========================

num = 45

print(f"Number: {num}")
print(f"Binary: {num:b}")
print(f"Octal: {num:o}")
print(f"Hexadecimal: {num:x}")


# =========================
# USING F-STRING WITH INPUT()
# =========================

name = input("Enter name: ")
age = int(input("Enter age: "))

print(f"Hello {name}, you will be {age + 1} next year.")


# =========================
# COMMON MISTAKES
# =========================

# ❌ Wrong:
# print(f"My age is" {age})

# ❌ Wrong:
# print("My age is {age}")

# ✅ Correct:
# print(f"My age is {age}")


# =========================
# COMPARISON WITH OLD METHODS
# =========================

name = "Naseem"

# Old style
print("My name is", name)

# format() method
print("My name is {}".format(name))

# f-string (best)
print(f"My name is {name}")


# =========================
# IMPORTANT EXAM POINTS
# =========================

# • f-string starts with letter f
# • Variables are written inside {}
# • Expressions can be used inside {}
# • Faster and cleaner than other methods
# • Available only in Python 3.6+

"""
==================== END ====================
"""
