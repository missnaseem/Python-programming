"""
========================================================
            PYTHON OPERATORS - COMPLETE NOTES
========================================================

Topic:
- What is an Operator
- Types of Operators
- Arithmetic Operators
- Assignment Operators
- Comparison (Relational) Operators
- Logical Operators
- Identity Operators
- Membership Operators
- Operator Precedence
- Exam Points

--------------------------------------------------------
"""

# ======================================================
# 1️⃣ WHAT IS AN OPERATOR?
# ======================================================

# Operator = jo operation perform karta hai
# Example: +, -, *, /, ==, etc.

# Operand = jinke upar operation hota hai
# Example: a + b (a and b are operands)


# ======================================================
# 2️⃣ TYPES OF OPERATORS IN PYTHON
# ======================================================

# 1. Arithmetic Operators
# 2. Assignment Operators
# 3. Comparison (Relational) Operators
# 4. Logical Operators
# 5. Identity Operators
# 6. Membership Operators


# ======================================================
# 3️⃣ ARITHMETIC OPERATORS
# ======================================================

a = 10
b = 3

print(a + b)    # Addition → 13
print(a - b)    # Subtraction → 7
print(a * b)    # Multiplication → 30
print(a / b)    # Division → 3.333...
print(a % b)    # Modulus (remainder) → 1
print(a // b)   # Floor division → 3
print(a ** b)   # Power → 1000


# ======================================================
# 4️⃣ ASSIGNMENT OPERATORS
# ======================================================

x = 10
print(x)

x += 5    # x = x + 5
print(x)

x -= 3    # x = x - 3
print(x)

x *= 2    # x = x * 2
print(x)

x /= 4    # x = x / 4
print(x)


# ======================================================
# 5️⃣ COMPARISON (RELATIONAL) OPERATORS
# ======================================================

a = 10
b = 20

print(a == b)   # Equal to → False
print(a != b)   # Not equal → True
print(a > b)    # Greater than → False
print(a < b)    # Less than → True
print(a >= b)   # Greater than or equal → False
print(a <= b)   # Less than or equal → True


# ======================================================
# 6️⃣ LOGICAL OPERATORS
# ======================================================

# Used with conditions
# Result is True or False

x = True
y = False

print(x and y)   # False
print(x or y)    # True
print(not x)     # False


# Real example
age = 18
print(age >= 18 and age <= 60)   # True


# ======================================================
# 7️⃣ IDENTITY OPERATORS
# ======================================================

# Used to compare memory location

a = 10
b = 10
c = a

print(a is b)        # True
print(a is c)        # True
print(a is not b)    # False


# ======================================================
# 8️⃣ MEMBERSHIP OPERATORS
# ======================================================

# Used to check value exists in sequence

data = [10, 20, 30, 40]

print(20 in data)        # True
print(50 in data)        # False
print(50 not in data)    # True


text = "PYTHON"
print("P" in text)       # True
print("Z" not in text)   # True


# ======================================================
# 9️⃣ OPERATOR PRECEDENCE
# ======================================================

# Order of execution (high → low):
# 1. ()
# 2. **
# 3. *, /, //, %
# 4. +, -
# 5. Comparison
# 6. Logical

result = 10 + 3 * 2
print(result)    # 16 (not 26)

result = (10 + 3) * 2
print(result)    # 26


# ======================================================
# 🔟 OPERATORS WITH INPUT()
# ======================================================

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(f"Sum = {a + b}")
print(f"Difference = {a - b}")
print(f"Product = {a * b}")


# ======================================================
# 1️⃣1️⃣ IMPORTANT EXAM POINTS
# ======================================================

# • Operators perform operations on operands
# • Arithmetic operators are used for calculations
# • Comparison operators return True or False
# • Logical operators combine conditions
# • is / is not compare memory location
# • in / not in check membership
# • Operator precedence decides execution order


"""
==================== END OF OPERATORS NOTES ====================
"""
