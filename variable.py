"""
========================================================
                PYTHON VARIABLES - NOTES
========================================================

Topic:
- What is a Variable
- Rules for Variables
- Assigning Values
- Multiple Assignment
- Reassigning Variables
- Variable Types
- Exam Points

--------------------------------------------------------
"""

# =========================
# WHAT IS A VARIABLE?
# =========================

# Variable = value ko store karne ke liye ek name
# Variable ek container (box) ki tarah hota hai

x = 10
print(x)          # 10


# =========================
# VARIABLE NAME RULES
# =========================

# 1. Variable name must start with a letter or underscore (_)
# 2. It cannot start with a number
# 3. No spaces allowed
# 4. No special symbols except underscore
# 5. Variable names are case-sensitive

name = "Naseem"
_age = 18

# Invalid examples (ERROR):
# 1name = "abc"
# my name = "abc"
# @age = 20


# =========================
# CASE SENSITIVITY
# =========================

a = 10
A = 20

print(a)     # 10
print(A)     # 20

# a and A are different variables


# =========================
# ASSIGNING VALUES
# =========================

# Variable ka value = ke through assign hota hai

num = 100
price = 99.5
status = True
text = "Python"

print(num, price, status, text)


# =========================
# CHECK VARIABLE TYPE
# =========================

print(type(num))     # int
print(type(price))   # float
print(type(status))  # bool
print(type(text))    # str


# =========================
# REASSIGNING VARIABLES
# =========================

# Same variable ko naya value diya ja sakta hai

x = 10
print(x)

x = 25      # value changed
print(x)


# =========================
# MULTIPLE ASSIGNMENT
# =========================

# One line me multiple variables

a, b, c = 1, 2, 3
print(a, b, c)

# Same value to multiple variables
x = y = z = 50
print(x, y, z)


# =========================
# DYNAMIC TYPING
# =========================

# Python dynamically typed language hai
# Variable ka type value ke according change hota hai

data = 10
print(type(data))    # int

data = "ten"
print(type(data))    # str


# =========================
# VARIABLE USING INPUT()
# =========================

# input() always returns string

name = input("Enter your name: ")
print(name)
print(type(name))    # str


# =========================
# VARIABLE WITH TYPE CASTING
# =========================

age = input("Enter age: ")
age = int(age)

print(age + 1)


# =========================
# IMPORTANT EXAM POINTS
# =========================

# • Variable stores data
# • Python is case-sensitive
# • Variables do not need data type declaration
# • Python is dynamically typed
# • input() always returns string
# • Type casting used to change data type


"""
==================== END ====================
"""
