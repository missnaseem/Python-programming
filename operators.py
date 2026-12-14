#arthematic operators
from ast import Expression


print("sum:" , 1 + 2)
print("difference" , 1 - 2)
print("product"  , 1*2)
print("division" , 2/1)
print("floor division" , 3//2)
print("remainder", 3%2)
print("exponentiation" , 3**2)

#assignment operators
n1=5
n2=n1
print(n1 , n2)
n2 *= n1
print(n1 , n2)

#comparison operators
n1=1
n2=2
print(n1==n2)
print(n1!=n2)
print(n1<n2)
print(n1>n2)
print(n1<=n2)
print(n1>=n2)

#logiacl operators
statement1 = 3>2
statement2 = 2<3
print(statement1 and statement2)
print(statement1 or statement2)
print(not(statement2))
 
#identity operators
exp1 = "apple"
exp2 = "banana"
print(exp1 is exp2)
print(exp1 is not exp2)

#membership operators
fruits= ("apple","banana","cherry")
print("banana" in fruits)
print("orange" not in fruits)

#bitwaise opertaors
a = 5
b = 3
print("a & b :" , a & b)
print("a or b:'" , a | b)
print("a xor b:" , a ^ b)


