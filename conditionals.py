"""
========================================================
        PYTHON CONDITIONAL STATEMENTS - NOTES
========================================================

Topic:
- What is a Conditional Statement
- if statement
- if-else statement
- if-elif-else ladder
- Nested if
- Conditions with logical operators
- Common mistakes
- Exam Points

--------------------------------------------------------
"""

# ======================================================
# 1️⃣ WHAT IS A CONDITIONAL STATEMENT?
# ======================================================

# Conditional statement = decision lene ke liye use hota hai
# Condition True hui → code run
# Condition False hui → code skip

# Python me conditions mostly:
# >, <, >=, <=, ==, !=
# and, or, not


# ======================================================
# 2️⃣ IF STATEMENT
# ======================================================

# if condition:
#     code

age = 18

if age >= 18:
    print("Eligible to vote")


# ======================================================
# 3️⃣ IF–ELSE STATEMENT
# ======================================================

marks = 40

if marks >= 35:
    print("Pass")
else:
    print("Fail")


# ======================================================
# 4️⃣ IF–ELIF–ELSE (LADDER)
# ======================================================

marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")


# ======================================================
# 5️⃣ NESTED IF (IF INSIDE IF)
# ======================================================

age = 20
has_id = True

if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("ID required")
else:
    print("Underage")


# ======================================================
# 6️⃣ CONDITIONS WITH LOGICAL OPERATORS
# ======================================================

# and → both conditions True
# or  → any one True
# not → opposite

age = 25
citizen = True

if age >= 18 and citizen:
    print("Can vote")
else:
    print("Cannot vote")


# ======================================================
# 7️⃣ CONDITIONAL STATEMENTS WITH INPUT()
# ======================================================

num = int(input("Enter a number: "))

if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")


# ======================================================
# 8️⃣ EVEN OR ODD PROGRAM
# ======================================================

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")


# ======================================================
# 9️⃣ COMPARISON OF TWO NUMBERS
# ======================================================

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("a is greater")
elif a < b:
    print("b is greater")
else:
    print("Both are equal")


# ======================================================
# 🔟 COMMON MISTAKES
# ======================================================

# ❌ Missing colon (:)
# ❌ Wrong indentation
# ❌ Using = instead of ==
# ❌ Writing elif without if


# ======================================================
# 1️⃣1️⃣ IMPORTANT EXAM POINTS
# ======================================================

# • if is used to check condition
# • else runs when condition is False
# • elif is used for multiple conditions
# • Indentation is mandatory in Python
# • Conditions return True or False
# • Comparison operators are used in conditions


"""
==================== END OF CONDITIONAL STATEMENTS ====================
"""
