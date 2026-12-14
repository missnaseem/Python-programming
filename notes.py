# topic list = basics , setup print , variables , f string , function
#              data type , type casting
#              string slicing and slicing methods
#             operators 1
# lecture stamp upto = 1 hr 15 min

#print function
print("assalamualaikum")



# =========================
# WHAT IS A VARIABLE?
# =========================

# Variable = value ko store karne ke liye ek name
# Variable ek container (box) ki tarah hota hai

#variables
a=10
b=15
c=a+b
print (c)

# 1. Variable name must start with a letter or underscore (_)
# 2. It cannot start with a number
# 3. No spaces allowed
# 4. No special symbols except underscore
# 5. Variable names are case-sensitive


#anything can be assigned to variables despite the keywords...!!!
printinfo=print 
print(printinfo)


# =========================
# WHAT IS AN F-STRING?
# =========================

# f-string = formatted string
# Used to print variables inside string easily
# Introduced in Python 3.6+

#f string
job_title="data analyst"
job_location="hyderabad"
job_salary= 100000

#syntax
#print(f" the details needed to be printed")
print(f"JOB:{job_title} \n LOCATION:{job_location} \n SALARY:{job_salary}")

#FUNCTION
#function parameters
job_title="data analyst"
job_location="hyderabad"
job_salary= 100000

#function in python is written using keyword "def"
def displayinfo(job_title, job_location , job_salary):
    return print(f"JOB:{job_title} \n LOCATION:{job_location} \n SALARY:{job_salary}")

#calling function
displayinfo(job_title,job_location,job_salary)

#data type
a=int(1) #integers
b=float(1.1) #decimals
c=bool("yes") #true/false
print(a)

#type keyword is used to print the type of data type
print(type(a))

'''
# =========================
# STRING INTRODUCTION
# =========================
'''

# String = collection of characters
# Strings are IMMUTABLE (cannot be changed)

s = "PYTHON"

print(s)            # PYTHON


# =========================
# POSITIVE INDEXING
# =========================

# Index starts from 0

print(s[0])         # P
print(s[1])         # Y
print(s[2])         # T


# =========================
# NEGATIVE INDEXING
# =========================

# Negative index starts from -1 (last character)

print(s[-1])        # N
print(s[-2])        # O
print(s[-6])        # P


# =========================
# STRING SLICING (COLON SYSTEM)
# =========================

# Syntax:
# string[start : end : step]

s = "COMPUTER"

print(s[0:4])       # COMP
print(s[2:6])       # MPUT
print(s[:3])        # COM
print(s[3:])        # PUTER


# =========================
# NEGATIVE SLICING
# =========================

print(s[-4:])       # TER
print(s[1:-1])      # OMPUTE


# =========================
# DOUBLE COLON (::) - SKIP LOGIC
# =========================

# :: controls skipping
# number = how many indexes to skip

print(s[::1])       # COMPUTER
print(s[::2])       # CMUE
print(s[::3])       # CPTR


# =========================
# REVERSE STRING
# =========================

# Negative step means reverse direction

print(s[::-1])      # RETUPMOC
print(s[::-2])      # RTPO


# =========================
# GOLDEN RULE
# =========================

# ::  = skip logic
# number = skip count
# -  = reverse direction


# =========================
# STRING METHODS
# =========================

text = "  python language  "

print(text.upper())                     # PYTHON LANGUAGE
print(text.lower())                     # python language
print(text.strip())                     # python language
print(text.find("lang"))                # 8
print(text.replace("python", "java"))   # java language
print(text.count("a"))                  # 2


# =========================
# METHODS DO NOT CHANGE ORIGINAL STRING
# =========================

print(text)     # original string remains same


# =========================
# REAL PRACTICE
# =========================

word = "INDIA"

print(word[-1])     # A
print(word[1:-1])   # NDI
print(word[::-1])   # AIDNI


# =========================
# IMPORTANT EXAM POINTS
# =========================

# • Strings are immutable
# • Slicing does not change original string
# • Methods return a new string
# • End index is NOT included
# • Negative indexing is allowed

'''
# =========================
# WHAT IS TYPE CASTING?
# =========================
'''
# Type Casting = ek data type ko doosre data type me convert karna
# Example: int -> float, str -> int, etc.

# Two types:
# 1. Implicit Type Casting (automatic)
# 2. Explicit Type Casting (manual)

# =========================
# EXPLICIT TYPE CASTING
# =========================

# Programmer khud convert karta hai
# Using built-in functions:
# int(), float(), str(), bool()


a=10 #its a int
b=str(a) #type casted to string
print(b) 
print(type(b)) #printed as string
# =========================
# IMPORTANT EXAM POINTS
# =========================

# • Type casting means converting one data type to another
# • Implicit casting is automatic
# • Explicit casting is done manually
# • int() removes decimal part, does NOT round off
# • Only numeric strings can be converted to int
# • input() always returns string