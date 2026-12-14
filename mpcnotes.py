# Task
'''
try grade calculator using if elif else
# A, B, C, D, E and F(<50)
one sub mark --> 1-100
edge cases --> <0 or >100-->invalid -- IMP

sub task 1: use logical and --> >90 and <=100
sub task 2: no logical operator --> concentrate on the order
'''
#hw
marks = int(input("Enter your marks (1-100): "))

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks > 90 and marks <= 100:  # Using logical and
    print("Your Grade: A")
elif marks > 80:  # Order ensures no need for logical and
    print("Your Grade: B")
elif marks > 70:
    print("Your Grade: C")
elif marks > 60:
    print("Your Grade: D")
elif marks >= 50:
    print("Your Grade: E")
else:
    print("Your Grade: F")

#printing special characters like ] \ etc
print("Hello World")
print('Hello World:)')

print("""Hello World
                        \n welcome to Python class!

:)""")
print('''Hello World''')

print("Hello World")
print('Hello World:)')


#different output than before
print("""Hello World
                        \n welcome to Python class!

:)""")
print('''Hello World''')

# \n " "
# We're discussing about "\n" now!
print("We're discussing about \"\\n\" and \"\\t\" now!")



# variable
'''
no number in the beginning
only symbol allowed --> _
reserved keywords can't be used
no space
'''
# 123abc = 10 # SyntaxError: invalid decimal literal
# abc$123 = 10 # SyntaxError: invalid syntax
# abc 123 = 10 # SyntaxError: invalid syntax
# True = 10 # SyntaxError: cannot assign to True


#keyword list
from keyword import kwlist
print(kwlist, len(kwlist))


# sum and max built in key words should not be used to name variable coz they lose their original functionality
print(sum([1,2,3]))
print(max([1,2,3]))


#f string

# f-strings - 3.8+
# concatenation
# method 1 --> +
name = "ABC"
lang = "Python"
year = 2025
print(name + "is learning" + lang + "in the year" + year +".") # int str type casting error

print(name + "is learning" + lang + "in the year" + str(year)+".")
# drawback: no proper spacing

print(name + " is learning " + lang + " in the year " + str(year)+".")
# manual spacing

# method 2 --> , --> comma separated string
# advantage --> no need to use str()
print(name , " is learning " , lang , " in the year " , year,".")
# if manual spacing is given, there will be extra spaces

print(name , "is learning" , lang , "in the year" , year,".")
# drawback: spacing near the . can't be adjusted.

# method 3 --> format() built in method
print("{} is learning {} in the year {}.".format(name,lang,year))
# empty placeholders

print("{} is learning {} in the year {}. {} is interesting.".format(name,lang,year,lang))
# redundant parameteres

print("{0} is learning {1} in the year {2}. {1} is interesting.".format(name,lang,year))
# index based placeholders

# drawback: logical error
print("{0} is learning {1} in the year {2}. {2} is interesting.".format(name,lang,year))

# keyword based placholders
print("{n} is learning {l} in the year {y}. {l} is interesting.".format(n=name,l=lang,y=year))
# drawback: complicated when more variables are there

# method 4 --> f-strings
print(f"{name} is learning {lang} in the year {year}. {lang} is interesting. We can do addition easily like this --> {10+10}. ₹ $")

#input qstns
# input
a = input() # 7
b = input() # 3
c = a+b
print(c)
'''
a) 10
b) something else
'''
#to make any calculations in input it self u should use eval to make any operations....to make it easy..!!!
d = int(eval(input("Enter the expression ")))
print(d)

#concatenation and repetition

#repetition (* operator)
print(input() + input()) # concatenation
# Errors in concatenation and repetition
# concatenation --> str + int and vice versa is ERROR
print("1" + "2") #a # concatenation 12
print(1 + "2") #b # TypeError: unsupported operand type(s) for +: 'int' and 'str'
print("1" + 2) #c # TypeError: unsupported operand type(s) for +: 'int' and 'str'
print(1+2) #d # addition 3
# repetition # str * str / list * list --> ERROR
# print("1" * "2") #a # TypeError: can't multiply sequence by non-int of type 'str'
print(1 * "22") #b # 22 will be repeated 1 time
print("11 " * 20) #c # 11 will be repeated 20 times
print(1 * 2) #d # multiplication 2


'''
arithmetic --> int/float
+ - * / // % **

relational --> Boolean
< <= > >= == !=

logical op --> and or not
'''
print(10 == 10 and 10!=10) # T and F

print(type(10!=10)) # False --> Boolean
print(type(10//3))
print(type(10/3))

print(10/3) # quotient with decimal
print(10//3) # quotient without decimal
print(10%3) # remainder

print(f"{(10/3):.10f}")
print(round(10/3, 5))
print(round(10/3)) # equivalent to //

print(10 ** 3)
print(pow(10,3))

# shift
print( 7 << 2)
print( 7 >> 2)
print( 7 >> 3)

print(bin(7)) # 111
print(bin(28)) # 11100

# control structures
# single statement - no indentation
a = 7
if a > 10: print(a)
else: print("less than 10")

# proper indedntation should be used when there is multiple statements
a = 18
if a > 10:
  print(a)
  print("greater than 10")
else:
  print("less than 10")

  # drawback - no proper readability
a = 18
if a > 10: print(a);print("greater than 10") # ; is used as a splitter when used multiple statements without indendation
else:print("less than 10")


# fizzbuzz

'''
n --> user input
n is div by 3 --> Fizz
n is div by 5 --> Buzz
n is div by 3 and 5 --> FizzBuzz
n is not div by 3 or 5 --> n

test cases
1. 3 -- Fizz --> :)
2. 5 -- Buzz --> :)
3. 7 -- 7 --> :)
4. 15 -- FizzBuzz --> :( -- Fizz
'''
# logical mistake

n = int(input())
if n%3 == 0: print("Fizz")
elif n%5 == 0: print("Buzz")
elif n%3 == 0 and n%5 == 0: print("FizzBuzz")
else: print(n)

n = int(input())
if n%3 == 0 and n%5 == 0: print("FizzBuzz") # most prioritized case
elif n%3 == 0: print("Fizz")
elif n%5 == 0: print("Buzz")
else: print(n)

#loops
# while and for
# init, condition, body of the loop, incre/decre
i = 1
while i <= 10:
  print(i, end = " ")
  i += 1 # i = i + 1; we dont have i++
# for --> condition and body of the loop
print()
for i in range(1,11): # start, end+1, step = 1
  print(i, end = " ")

i = 10
while i > 0:
  if i == 1: # pattern related programs and string - codekata
    print(i)
  else:
    print(i, end = " ")
  i-=1

  for i in range(10, 0, -1):
   if i == 1: print(i)
  else: print(i, end = " ")

  # even and odd num using for loop
for i in range(1, 51):
  if i%2 == 0: print(i, end = " ")
print()
for i in range(1, 51):
  if i%2 != 0: print(i, end = " ")

  for i in range(1,51,2): # odd
    print(i, end =" ")
print()
for i in range(2,51,2): # even ; change is in the starting value
  print(i, end =" ")

  # while else suite
i = 1
while i <= 5:
  print(i, end = " ")
  i+=1
else: # when the while loop condition is getting failed
  print()
  print("While loop stopped i =", i)
print("Outside while else suite")

# while else suite with break
i = 1
while i <= 5:
  if i == 3: break
  print(i, end = " ")
  i+=1
else: # else will also be skipped when the break statement is executed
  print()
  print("While loop stopped i =", i)
print("\nOutside while else suite")

# while else suite with continue
i = 1
while i <= 5:
  if i % 2 == 0:
    i+=1
    continue # skipping the even numbers
  print(i, end = " ")
  i+=1
else: # else will be executed
  print()
  print("While loop stopped i =", i) # i is not 5; but incre to 6 and stopped
print("Outside while else suite")

# for else suite
for i in range(1,11):
  if i % 3 == 0:
    i+=1
    continue
  print(i, end= " ")
else:
  print()
  print("For loop stopped i =", i) # i = 10; at 10 itself its stopped
print("Outside for else suite")

for i in range(1,11):
  if i % 3 == 0:
    i+=1
    break
  print(i, end= " ")
else:
  print()
  print("For loop stopped i =", i) # i = 10; at 10 itself its stopped
print("Outside for else suite")

# functions
def check_odd_even(n):
  if n % 2 == 0:
    print(f"{n} is even.")
  else:
    print(f"{n} is odd.")

check_odd_even(7)
check_odd_even(int(input()))

# one line if else with return
def check_odd_even(n):
  return f"{n} is Even" if n % 2 == 0 else f"{n} is Odd"

print(check_odd_even(7))
print(check_odd_even(int(input())))

'''
1. with parameters, with return type
2. with parameters, without return type
3. without parameters, with return type
4. without parameters, without return type
'''

# 1. with parameters, with return type
def addition1(a,b):
  return a+b

# commonly made errors
# mandatory print statement / var
addition1(1,2) # 3 # missing
addition1(10,10) # 20

f1 = addition1(1,2) # 3 # getting later; printing later
print(f1)
print(addition1(10,10)) # 20 # available

# 2. with parameters, without return type
def addition2(a,b):
  print(f"The sum of {a} and {b} is {a+b}")
  # when the function is not having return statement, it returns None

# mistake - usage of print/var is the mistake
print(addition2(2,3))
f2 = addition2(100,-100)
print(f2)

addition2(2,3)
addition2(100,-100)

# 3. without parameters, with return type
def addition3():
  a,b = int(input()), int(input())
  return a+b

# print/var
print(addition3())
f3 = addition3()
print(f3)

# 4. without parameters, without return type
def addition4():
  a,b = map(int,input().split()) # for codekata
  print(f"The sum of {a} and {b} is {a+b}")

addition4()
addition4()

a,b = map(int,input().split())
print(a,b, type(a), type(b))

a,b = input().split()
print(a,b, type(a), type(b))
a,b = int(a), int(b)
print(a,b, type(a), type(b))

arr = input().split()
print(arr) # string list
arr = list(map(int,input().split()))
print(arr) # integer list

# default parameters in functions
def multiplication(a = 1, b = 1):
  print(f"The product of {a} and {b} is {a*b}.")

multiplication() # default param of a and b
multiplication(10) # default param is for b
multiplication(10,20) # default param is overwritten by the param we passed

# common mistake in default param
def sub(a=1, b=1):#here b=1 is not the error....instead b is error....i added b=1 coz its giving me error to run the file...its just a min adjustement..!!!
  print(a-b)

sub()

def sub(a, b=1): #if only one param should be made default means, that should be the last parameter
  print(a-b)

sub(10)
sub(10,20)
sub()

# var length args
def addition(*args):
  print(args, type(args))
  print(sum(args))

addition()
addition(1)
addition(1,2)
addition(1,2,3)
addition(1,2,3,4)
addition(*range(1,101)) # * is for unpacking

print(*range(1,101)) # unpacking

print(list(range(1,101)))

def product(*args):
  res = 1
  for i in args:
    res *= i
  print(res)

product(1,2)
product(1,2,3)
product(1,2,3,4)
product(*range(1,11))

# recursion
def ifactorial(n):
  f = 1
  for i in range(1,n+1):
    f*=i
  return f

print(ifactorial(5))

def rfactorial(n):
  # base case
  if n == 1:
    return 1
  # recursive case
  else:
    return rfactorial(n-1) * n

print(rfactorial(5))

'''
n = 5
rF(5) = 120
if 5 == 1  False --> rF(4) * 5 = {24} * 5 = return {120}
                     if 4 == 1 ? False --> rF(3) * 4 = {6} * 4 = return {24}
                                          3 == 1 ? False --> rF(2) * 3 = {2} * 3 = return {6}
                                                             2 == 1 ? False --> rF(1) * 2 = {1} * 2 = return {2}
                                                                                1 == 1? True --> if return {1}

'''

# swapping
# with third var
cup1 = "mango"
cup2 = "chocolate"
print(f"Before swapping cup1 = {cup1} and cup2 = {cup2}")
temp = cup1
cup1 = cup2
cup2 = temp
print(f"After swapping cup1 = {cup1} and cup2 = {cup2}")

# without third var - applicable only for numbers
# + - -
a = 5
b = 2
print(f"Before swapping a = {a} and b = {b}")
a = a + b
b = a - b
a = a - b
print(f"After swapping a = {a} and b = {b}")

a = 10
b = 2
print(f"Before swapping a = {a} and b = {b}")
a = a * b
b = a // b
a = a // b
print(f"After swapping a = {a} and b = {b}")

# one line swapping; swapping using tuple method
a = 1
b = 2
print(f"Before swapping a = {a} and b = {b}")
a,b = b,a
print(f"After swapping a = {a} and b = {b}")

# Lists
'''
hetero - all datatype
[] or list()
list index starts from 0
last element - len(list) - 1
'''

l1 = ["abc", 123, 3.14, True, 2+1j, [1,2,3]]
print(l1)
print(len(l1))
# first element
print(l1[0])
# last element
print(l1[len(l1)-1]) # formula
print(l1[-1]) # negative indexing
print(l1[2]) # left to right means starting from 0
print(l1[-4]) # right to left means starting from -1

# for loops
# for with range - index based for loop
for i in range(len(l1)): # 0, len(l1)-1+1
  print(i, "-->", l1[i]) # i is index; l1[i] is value

  # sequence for loop - access only the value
for i in l1:
  print(i)

  idx = 0 # with another value for index in sequence for loop
for i in l1:
  print(idx, "-->", i)
  idx+=1

  # for loop with enumerate - index and value
for i,v in enumerate(l1):
  print(i, "-->", v)

  # for with zip
l2 = []
for i in l1:
  l2.append(type(i))
print(l2)

# len(l1) is equal to len(l2)
# for with range
for i in range(len(l1)):
  print(i,":",l1[i], "-->", l2[i])

  l1.append(("a", "b"))
print(l1)

for i in range(len(l1)):
  print(i,":",l1[i], "-->", l2[i])

  for i,j in zip(l1,l2): # can't access index
 # print(i, "-->", j)

   l2.append(type(l1[-1]))
print(l2)

idx = 0
for i,j in zip(l1,l2):
  print(idx,":",i, "-->", j)

  # sequence + enumerate + zip
for idx,(i,j) in enumerate(zip(l1,l2)):
  print(idx,":",i, "-->", j)

  # list methods

# add elements - append, insert, extend
l3 = [1,2,3,4,5]
print(l3)
# append - adding elements at the end
l3.append(7)
print(l3)

l3.append(7)
print(l3)

# insert - add the element at the desired position
print(l3)
l3.insert(5, 6) # idx, value
print(l3)

# append vs extend
print(l3, len(l3))
l3.append([1,2,3]) # a list is added as the last element
print(l3, len(l3))

print(l3, len(l3))
l3.extend([1,2,3]) # a list is unpacked and added as 3 individual elements
print(l3, len(l3))

l3.append(1)
print(l3)

# removing elements - pop, del, remove
print(l3)
l3.pop() # it removes the element at -1
print(l3)

print(l3)
l3.pop(7)
print(l3)

# error in pop
print(l3)
l3.pop(70)
print(l3)

print(l3)
idx = 70 # +ve index
if idx < len(l3): l3.pop(idx)
else: print("IndexError: pop index out of range")
print(l3)

print(l3)
idx = -70 # -ve index
if idx < len(l3): l3.pop(70)
else: print("IndexError: pop index out of range")
print(l3)

print(l3)
idx = -70 # -ve index
if idx < 0 and idx > -len(l3): l3.pop(idx)
else: print("IndexError: pop index out of range")
print(l3)

# del also explore the edge like above
print(l3)
del l3[0]
print(l3)

# remove - not based on index; but based on value
l3.remove(5)
print(l3)

l3.remove(5)
print(l3)

val = 5
if val in l3: l3.remove(val)
else: print("ValueError: list.remove(x): x not in list")

# index and count
print(l3.count(7))

print(l3.count(70))

print(l3.index(7))
print(l3.index(7,5))


# reverse and sort
# sort vs sorted
l4 = [10, 100, 2025, 7, 18]
print(l4)
l4.sort() # in place sorting; original list is modified
print(l4)

l4 = [10, 100, 2025, 7, 18]
print(l4)
l5 = sorted(l4) # return a new sorted list
print(l4, l5) # original, sorted

# descending order
l4 = [10, 100, 2025, 7, 18]
print(l4)
l4.sort(reverse=True) # in place
print(l4)

l4 = [10, 100, 2025, 7, 18]
print(l4)
l5 = sorted(l4, reverse = True) # return a new sorted list
print(l4, l5) # original, sorted

l6 = [1,2,3,4,5]
print(l6)
l6.reverse() # in place
print(l6)

l6 = [1,2,3,4,5]
print(l6)
l7 = list(reversed(l6)) # return a new reversed list
print(l6, l7) # original, reversed

reversed(l6)

# Task:
'''
Try code the fibonacci using recursion and iteration
+ paper pen work
'''
def fibonacci_recursive(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci_recursive(n-1) + fibonacci_recursive(n-2)


def fibonacci_iterative(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n+1):
        a, b = b, a + b
    return b

# Testing the functions
n = 10
print("Recursive Fibonacci:", fibonacci_recursive(n))
print("Iterative Fibonacci:", fibonacci_iterative(n))