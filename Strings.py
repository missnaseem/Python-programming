"""
========================================================
        PYTHON STRING, SLICING & METHODS - NOTES
========================================================

Topic:
- What is a String
- String Indexing
- Positive & Negative Indexing
- String Slicing (Colon System)
- Double Colon (::) Skip Logic
- Reverse String
- String Methods
- Important Exam Points

--------------------------------------------------------
"""

# ======================================================
# 1️⃣ WHAT IS A STRING?
# ======================================================

# String = characters ka collection
# String ko single (' ') ya double (" ") quotes me likhte hain
# Strings are IMMUTABLE (change nahi hoti)

s = "PYTHON"
print(s)


# ======================================================
# 2️⃣ STRING INDEXING
# ======================================================

# Indexing starts from 0 (left to right)

#   P   Y   T   H   O   N
#   0   1   2   3   4   5

print(s[0])     # P
print(s[3])     # H


# ======================================================
# 3️⃣ NEGATIVE INDEXING
# ======================================================

# Negative indexing starts from -1 (right to left)

#   P   Y   T   H   O   N
#  -6  -5  -4  -3  -2  -1

print(s[-1])    # N
print(s[-2])    # O
print(s[-6])    # P


# ======================================================
# 4️⃣ STRING SLICING (COLON SYSTEM)
# ======================================================

# Syntax:
# string[start : end : step]

# end index is NOT included

s = "COMPUTER"

print(s[0:4])   # COMP
print(s[2:6])   # MPUT
print(s[:3])    # COM
print(s[3:])    # PUTER


# ======================================================
# 5️⃣ NEGATIVE SLICING
# ======================================================

print(s[-4:])    # TER
print(s[1:-1])   # OMPUTE


# ======================================================
# 6️⃣ DOUBLE COLON (::) – SKIP LOGIC
# ======================================================

# :: means skip system
# number = kitne index ka jump

print(s[::1])    # COMPUTER (no skip)
print(s[::2])    # CMUE (har doosra)
print(s[::3])    # CPTR


# ======================================================
# 7️⃣ REVERSE STRING
# ======================================================

# Negative step = peeche se start

print(s[::-1])    # RETUPMOC
print(s[::-2])    # RTPO


# ======================================================
# 8️⃣ GOLDEN RULE (VERY IMPORTANT)
# ======================================================

# ::  = skip logic
# number = kitna skip
# -  = reverse direction


# ======================================================
# 9️⃣ STRING METHODS
# ======================================================

# Methods = ready-made functions
# Dot (.) laga ke use hote hain

text = "  python language  "

print(text.upper())                     # PYTHON LANGUAGE
print(text.lower())                     # python language
print(text.strip())                     # python language
print(text.find("lang"))                # 8
print(text.replace("python", "java"))   # java language
print(text.count("a"))                  # 2


# ======================================================
# 🔟 ORIGINAL STRING DOES NOT CHANGE
# ======================================================

print(text)   # same as before (immutable)


# ======================================================
# 1️⃣1️⃣ STRING WITH F-STRING + METHODS
# ======================================================

name = "Naseem"

print(f"Upper: {name.upper()}")
print(f"Length: {len(name)}")


# ======================================================
# 1️⃣2️⃣ REAL PRACTICE
# ======================================================

word = "INDIA"

print(word[0])        # I
print(word[-1])       # A
print(word[1:4])      # NDI
print(word[::-1])     # AIDNI


# ======================================================
# 1️⃣3️⃣ IMPORTANT EXAM POINTS
# =
