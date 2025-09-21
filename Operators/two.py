#Arithmetic Operators:( + - * / // ** % )
#=========================================

# a=10
# b=20
# print(a+b)

# a=10
# b=20
# print(a-b)

# a=10
# b=20
# print(a*b)

# a=10
# b=2
# print(a/b)  #5.0

# a=10
# b=2
# print(a//b)  #5

# a=10
# b=2.0
# print(a//b)  #5.0

# a=10
# b=2
# print(a**b) #100


# Relational Operators:( > < >= <= == != )
#=========================================

# a = 10 
# b = 20
# print(a>b)  #False

# a = 10 
# b = 20
# print(a<b)  # True

# a = 10 
# b = 20
# print(a>=b) # False

# a = 10 
# b = 20
# print(a<=b) # True

#Logical Operators: (and or not)
#=========================================

# a = 20
# b = 25
# print(a>15 and b>30) # False

# a = 20
# b = 25
# print(a>10 or b>20) # True

# a = 20
# b = 25
# print(not(a>15 or b>30)) # False

# a = 20
# b = 25
# print(not(a>15 and b>30)) # True


#Bitwise Operators: ( & | ^ ~ << >> )
#=========================================

# a = 10                #  10- binary value is 01010
# b = 20                #  20- binary value is 10100 
# print(a&b)  # 0       #  Note: (and operator gives 1 if both bits are 1 otherwise gives 0)


# Assignment Operators: ( = += -= *= /= //= **= %= )
#======================================================

#Special Operators: 
#==================
     # 1)Identity Operators: (is , is not)  --- Represents the memory location/address of the variable.
     # 1)Membership Operators: (in , not in)--- Represents the sequence of the variable.
     
     
#Other Operators:
#================
 # 1)Ternary Operators: (if else)
 #Syntax: Variable = Value1 if Condition else Value2
 
#Example Program for Ternary Operator:

age = int(input("Enter your age:"))
Vote = "Your are Eligible to Vote" if age>=18 else "Your are not Eligible to Vote"
print(Vote)

#Output:
# Enter your age:21
# Your are Eligible to Vote



