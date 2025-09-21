# Iterative flow control:
#========================

# 1) For Loop:

# 1)print 1 to n numbers using for loop:

# number = int(input("Enter a number:"))
# for num in range(1, number,1):
#     print(num)


# 2)print even numbers from 1 to n using for loop:

# i)
# num = int(input("Enter a number: "))
# for n in range(0, num,2):
#     print(n)

# ii)
# num = int(input("Enter a number: "))
# for n in range(1, num):
#     if n % 2 == 0:
#         print(n)

# 3)Print factorial of a number using for loop:

# num = int(input("Enter a number:"))
# fact = 1
# for n in range(1, num+1):
#     fact = fact * n
# print("Factorial of", num, "is: ", fact)

# 4)Iterate over a list using for loop:
  
# fruits = ["apple","banana","cherry","grapes"]
# for fruit in fruits:
#     print(fruit)
    
#output:
# apple
# banana
# cherry
# grapes


# 2) While Loop:
#==================

# 1)Print 1 to n numbers using while loop:

# number = int(input("Enter a number: "))
# i=1
# while i <= number:
#     print(i)
#     i = i + 1


# 2) Print factorial of a number using while loop:

# number = int(input("Enter a number: "))
# fact = 1
# i = 1
# while i <= number:
#     fact = fact * i
#     i += 1
# print("Factorial of", number, "is:", fact)

# 3) Iterate over a list using while loop:

fruits = ["apple","banana","cherry","grapes"]
i = 0
while i < len(fruits):
    print(fruits[i])
    i += 1
    
#output:
# apple
# banana
# cherry
# grapes