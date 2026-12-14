#qstn 1
number = int(input("enter a number"))
if number >= 0 :
    print("the number is positive")
else :
    print("the number is negative ")

#qstn 2
number = int(input("enter a positive number"))
if number % 2 == 0:
    print("even")
else :
    print("odd")

#qstn 3
cp = int(input("enter your cost price: "))
sp = int(input("enter your selling price: "))
if sp > cp :
    print("profit of:" , sp - cp)
elif sp == cp :
    print("neither profit nor loss")
else :
    print("loss of:" , cp - sp)

#qstn 4
marks = int(input("enter your percentage here: "))
if marks >= 81 :
    print("very good")
elif marks >= 61 :
    print("good")
elif marks >= 41 :
    print("average")
else :
    print("fail")

#qstn 5 
englishmarks = int(input ( "enter your english marks: "))
mathsmarks = int(input("enter your maths marks: "))
if englishmarks > 80 and mathsmarks >80 :
    print("a grade")
else :
    print("fail")

englishmarks = int(input("enter your marks in eng here:"))
mathsmarks = int(input("enter your marks in math here:"))
if englishmarks >80 or mathsmarks > 80 :
    print("b grade")
else :
    print("fail")

englishmarks = int(input("enter your marks in eng here:"))
mathsmarks = int(input("enter your marks in math here:"))
if englishmarks <80 and mathsmarks < 80:
    print("c grade")

#qstn 6
number = int(input("enter a number :"))
if number>= 1000 and number<= 9999 :
    print("it is a 4 digit number")
else :
    print ("it is not 4 digit number")

#qstn 6
number1= int(input("enter your number here:"))
number2 = int(input("enter yout second number here: "))
number3 = int(input("enter your number 3 here: "))
if number1>number2 and number1>number3 :
    print("number1 is the greatest")
elif number2>number3 and number2>number1:
    print("number 2 is the greatest ")
else :
    print("number 3 is the greatest")

#qstn7
number1 = int(input("enter your number 1 here: "))
number2 = int(input("enter your number 2 here: "))
number3 = int(input("enter your number 3 here: "))
if number1 > number2 :
    if number1>number3 :
        print("number1 is the greatest ")
    else :
        print("number3 is the greatest")
else :
    if number2 >number3 :
        print("number2 is the greatest")
    else :
        print("number3 is the greatest")

num = int(input("enter a numbner here:"))
#checking wheether it is divisible by 15
if num % 15== 0:
    print("number is divisible by 15")
else :
    if num%3==0 or num%5==0:
        print("number is not divisible by 15 but divisible yby 3 or 5")
    else :
        print("number is neither divisible by 3 nor 5")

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
