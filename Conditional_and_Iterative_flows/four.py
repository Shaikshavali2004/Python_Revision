# Transfer flow control:
#========================

# 1) Break statement:
#=====================

# Print numbers from 1 to n, but stop if the number is 5:

# n = int(input("Enter a number: "))
# for i in range(1,n):
#     if i == 5:
#         break
#     print(i)
    
# output:
# Enter a number: 6
# 1
# 2
# 3
# 4


# 2) Continue statement:
#========================

# a)Print numbers from 1 to n,but skip if the number is 5:

# number = int(input("Enter a number: "))
# for i in range(1, number):
#     if i == 5:
#         continue
#     else:
#         print(i)


# b)number = int(input("Enter a number: "))
# i = 1
# while i < number:
#     if i == 5:
#         i += 1
#         continue
#     print(i)
#     i += 1
        

# c)Print odd numbers from 1 to 10

# for i in range(1, 11):
#     if i % 2 == 0:
#         # If the number is even, skip the rest of this iteration
#         continue
#     print(i)


# 3)Pass statement:

# a)Print numbers from 1 to n, but do nothing if the number is 5:

# num = int(input("Enter a number: "))
# for i in range(1, num):
#     if i == 5:
#         pass
#     else:
#         print(i)


num = int(input("Enter a number: "))
i = 1
while i <= num:
    if i == 3:
        pass
    else:
        print(i)
    i += 1