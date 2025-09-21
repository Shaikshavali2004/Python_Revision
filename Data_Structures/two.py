# List Data Structure:

# 1. Collection of items/elements as one entity is known as List.
# 2. List is a mutable.It means we can modify the elements of the list.
# 3. List allows duplicate values.
# 4. List allows hetrogeneous elements.
# 5. List can store elements based on index. Negative indexing is also possible.
# 6. List is defined in between [] square brackets.
# 7. List maintains order.


# Example:

l1 = []
l2 = [10,20.10,30,40,True,"Apple", [],(),None,{},10,20 ]
l3 = list(range(10))
l4 = eval(input("Enter the list elements:"))
l5 = "Apple,Banana,Mango,Orange".split() 

print(l1)
print(l2)
print(l3)
print(l4)
print(type(l4))
print(l5)

# output:
# Enter the list elements:[1,2,3,45]
# []
# [10, 20.1, 30, 40, True, 'Apple', [], (), None, {}, 10, 20]
# [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]  
# [1,2,3,45] 
# <class 'list'>
# ['Apple,Banana,Mango,Orange']