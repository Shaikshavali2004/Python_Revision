# 1) Conditional flow control:

#1)Example of if statement:

# a = 30 
# b =20
# if a>b:
#     print("a is greater than b")


#2)Example of if-else statement:

# a = 10 
# b =20
# if a>b:
#     print("a is greater than b")
# else:
#     print("b is greater than a")


#3)Example of if-elif-else statement:

age = int(input("Enter your age:"))

if age < 18:
    print("You are a minor.")
elif age >= 18 and age < 60:
    print("You are an adult.")
else:
    print("You are a senior citizen.")

