n1 = int(input("enter number 1:"))
operator = input("enter a operator")
n2 = int(input("enter number 2:"))

match operator :
    case"+" :
        print("sum is: " , n1 + n2)
    case "-" :
        print("difference is", n1 - n2)   
    case "*" :
        print("product is" , n1* n2)
    case "/" :
        print("quotient is " , n1 /n2)
    case "%" :
        print("remainder  is" , n1 % n2)
    case "**" :
        print("exponential form of numbers is ;" , n1 ** n2)
    case "//" :
        print("nearest whole number is :" , n1 // n2)
    case _ :
        print("enter a valid operator") 