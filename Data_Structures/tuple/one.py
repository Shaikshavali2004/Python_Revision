#Tuple Data Structure:

# 1. Tuple is a collection/group of elements as one entity.
# 2. Tuple maintains insertion order.
# 3. Tuple allows duplicate elements, and it allows hetrogeneous elements.
# 4. Tuple is immutable, i.e., we can't modify the elements of the tuple onece it is created.
# 5. Tuple is represented using ().
# 6. Tuple supports indexing and slicing.
# 7. Tuple allows nested tuples.

# Creating a tuple:

# t1=()
# t2=(10,20,30,20,10,30,40,50,"Hello",10.5,True)
# t3 = 10,20,30

# print((type(t1)))   #<class 'tuple'>
# print((type(t2)))   #<class 'tuple'>
# print((type(t3)))   #<class 'tuple'>
# print(t2)           #(10,20,30,20,10,30,40,50,"Hello",10.5,True)
# print(t3)           #(10, 20, 30)


# Accessing elements from a tuple:
# t2=(10,20,30,20,10,30,40,50,10.5)
# print(t2[0])
# print(t2[1])
# print(t2[-2])  # 50
# print(t2[3])
# print(t2[4])
# print(t2[5])
# print(t2[6])
# print(t2[7])
# print(t2[8])    # 10.5
# print(t2[9])    # IndexError: tuple index out of range

# Iterating a tuple using for loop and while loop:
#==================================================

#t2=(10,20,30,20,10,30,40,50,10.5)

# for i in t2:
#     print(i)
    
# output:
# 10
# 20
# 30
# 20
# 10
# 30
# 40
# 50
# 10.5

# i = 0
# while i < len(t2):
#     print(t2[i])
#     i += 1

# output:
# 10
# 20
# 30
# 20
# 10
# 30
# 40
# 50
# 10.5




