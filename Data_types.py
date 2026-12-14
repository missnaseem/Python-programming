"""
========================================================
            PYTHON DATA TYPES - COMPLETE NOTES
========================================================

Topic:
- What is a Data Type
- Types of Data Types
- Numeric Data Types
- Sequence Data Types
- Set Data Types
- Mapping Data Type
- Boolean Data Type
- None Type
- Mutable vs Immutable
- Exam Points

--------------------------------------------------------
"""

# ======================================================
# 1️⃣ WHAT IS A DATA TYPE?
# ======================================================

# Data Type = value ka type batata hai
# Python ko samajhne ke liye ki data ka nature kya hai

x = 10
print(type(x))     # <class 'int'>


# ======================================================
# 2️⃣ TYPES OF DATA TYPES IN PYTHON
# ======================================================

# Main built-in data types:
# 1. Numeric
# 2. Sequence
# 3. Set
# 4. Mapping
# 5. Boolean
# 6. NoneType


# ======================================================
# 3️⃣ NUMERIC DATA TYPES
# ======================================================

# (a) int  → whole numbers
a = 10
print(a, type(a))

# (b) float → decimal numbers
b = 10.5
print(b, type(b))

# (c) complex → real + imaginary
c = 2 + 3j
print(c, type(c))


# ======================================================
# 4️⃣ SEQUENCE DATA TYPES
# ======================================================

# Sequence = ordered collection of elements

# ------------------
# (a) STRING (str)
# ------------------

s = "Python"
print(s, type(s))

# String indexing & slicing
print(s[0])        # P
print(s[-1])       # n
print(s[1:4])      # yth


# ------------------
# (b) LIST
# ------------------

# List = ordered, mutable, allows duplicates

lst = [10, 20, 30, "python", 5.5]
print(lst, type(lst))

lst[0] = 100       # mutable
print(lst)


# ------------------
# (c) TUPLE
# ------------------

# Tuple = ordered, immutable, allows duplicates

tup = (10, 20, 30, "python")
print(tup, type(tup))

# tup[0] = 100   # ❌ error (immutable)


# ------------------
# (d) RANGE
# ------------------

r = range(1, 6)
print(list(r))     # [1, 2, 3, 4, 5]


# ======================================================
# 5️⃣ SET DATA TYPES
# ======================================================

# Set = unordered, mutable, NO duplicates

st = {10, 20, 30, 10}
print(st, type(st))


# ------------------
# (a) frozenset
# ------------------

# frozenset = immutable set

fs = frozenset([1, 2, 3, 2])
print(fs, type(fs))


# ======================================================
# 6️⃣ MAPPING DATA TYPE
# ======================================================

# (a) DICTIONARY (dict)
# key : value pairs
# unordered, mutable, keys unique

student = {
    "name": "Naseem",
    "age": 18,
    "course": "Python"
}

print(student, type(student))
print(student["name"])


# ======================================================
# 7️⃣ BOOLEAN DATA TYPE
# ======================================================

# bool → True or False

x = True
y = False

print(x, type(x))
print(y, type(y))

print(bool(0))       # False
print(bool(1))       # True
print(bool(""))      # False
print(bool("abc"))   # True


# ======================================================
# 8️⃣ NONE DATA TYPE
# ======================================================

# None = no value / empty value

a = None
print(a, type(a))


# ======================================================
# 9️⃣ MUTABLE vs IMMUTABLE
# ======================================================

# Mutable = changeable
# Immutable = not changeable

# Mutable:
# list, set, dict

# Immutable:
# int, float, str, tuple, bool

# Example:
x = 10
y = x
x = 20
print(y)   # 10 (unchanged)


# ======================================================
# 🔟 TYPE CHECKING
# ======================================================

a = 10
b = "python"

print(type(a))
print(type(b))


# ======================================================
# 1️⃣1️⃣ DATA TYPE WITH INPUT()
# ======================================================

# input() always returns string

num = input("Enter a number: ")
print(num, type(num))

num = int(num)
print(num, type(num))


# ======================================================
# 1️⃣2️⃣ IMPORTANT EXAM POINTS
# ======================================================

# • Data type defines type of data
# • Python is dynamically typed
# • input() returns string
# • list, set, dict are mutable
# • int, float, str, tuple are immutable
# • Dictionary stores data in key-value pairs
# • Set does not allow duplicates


"""
==================== END OF DATA TYPES NOTES ====================
"""


# ======================================================
# 🔟 TYPE CASTING (DATA TYPE CONVERSION)
# ======================================================

# Type Casting = ek data type ko doosre data type me convert karna
# Two types:
# 1. Implicit Type Casting (automatic)
# 2. Explicit Type Casting (manual)


# ------------------
# (a) IMPLICIT TYPE CASTING
# ------------------

# Python automatically convert karta hai
# Usually small type → big type

x = 10        # int
y = 2.5       # float

z = x + y     # int + float → float

print(z, type(z))    # 12.5 <class 'float'>


# ------------------
# (b) EXPLICIT TYPE CASTING
# ------------------

# Programmer khud convert karta hai
# Using int(), float(), str(), bool()

a = 12.7
b = int(a)           # float → int (decimal removed)

print(b, type(b))    # 12 <class 'int'>


# ------------------
# STRING TO INT
# ------------------

num = "100"
num2 = int(num)

print(num2 + 50)     # 150
print(type(num2))    # int


# ------------------
# INT TO STRING
# ------------------

age = 18
age_str = str(age)

print(age_str, type(age_str))   # "18" <class 'str'>


# ------------------
# BOOLEAN TYPE CASTING
# ------------------

print(bool(1))        # True
print(bool(0))        # False
print(bool(""))       # False
print(bool("Python")) # True


# ------------------
# INVALID TYPE CASTING
# ------------------

# This will give error because alphabets cannot be converted to int

# x = "python"
# y = int(x)   # ❌ ValueError


# ------------------
# TYPE CASTING WITH INPUT()
# ------------------

# input() always returns string

num = input("Enter a number: ")
num = int(num)        # explicit type casting

print(num + 10)

