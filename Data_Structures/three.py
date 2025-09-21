# List Methods:

# 1. append(): It is used to add a single element at the end of the list.
# 2. extend(): It is used to add multiple elements at the end of the list.
# 3. insert(): It is used to add a single element at the specified index.
# 4. remove(): It is used to remove the specified element from the list.
# 5. pop(): It is used to remove the element at the end of the list or at specified index.
# 6. clear(): It is used to remove all elements from the list.
# 7. index(): It is used to find the index of the specified element.
# 8. count(): It is used to count the occurrences of the specified element in the list.
# 9. sort(): It is used to sort the elements of the list in ascending order by default.
# 10. reverse(): It is used to reverse the order of the elements in the  list.
# 11. copy(): It is used to create a copy of the list.
# 12. len(): It is used to find the length of the list.
# 13. min(): It is used to find the minimum element in the list.
# 13. max(): It is used to find the maximum element in the list.
# 13. sum(): It is used to find the sum of the elements in the list.
# 14. list(): It is used to convert other data types to list such as tuple, set, str, range, dict etc.
# 15. del(): It is used to delete the list or specific elements from the list.

# Example:

# 1. append()
# l1 = [10,20,30,40,50]
# l1.append(60)
# print(l1) # [10,20,30,40,50,60]

# 2. extend():
# l1 = [10,20,30,40,50]
# l1.extend([10])
# print(l1)  # [10, 20, 30, 40, 50, 10]

# 3. insert():

# l2=[10, 20, 30, 10]
# l2.insert(2, 100)
# print(l2)  #[10, 20, 100, 30, 10]

# 4. remove():

# l4=[10, 20, 100, 30, 10]
# l4.remove(100)
# print(l4)     # [10, 20, 30, 10]

# 5. pop():

# l5=[10, 20, 100, 30, 10]
# #l5.pop()
# l5.pop(2)
# # print(l5)   # [10, 20, 100, 30]
# print(l5)   # [10, 20, 30, 10]

# 6. clear():
# l6 = [10, 20, 100, 30, 10]
# l6.clear()
# print(l6)  # []

# 7. index():

# l7 = [10,20,30,40,50]
# print(l7.index(30))     # 2

# 8. count():

# l8 = [10,20,30,20,50,30,10,10,30]
# print(l8.count(30))                   # 3

# 9. sort():

# l8 = [10,20,30,20,50,30,10,10,30,40,25]
# # l8.sort()
# # print(l8)          # [10, 10, 10, 20, 20, 25, 30, 30, 30, 40, 50]
# l8.sort( reverse=True)
# print(l8)            # [50, 40, 30, 30, 30, 25, 20, 20, 10, 10, 10]

# 10. reverse():

# l9 = [50, 40, 30, 30, 30, 25, 20, 20, 10, 10, 10]
# l9.reverse()
# print(l9)      # [10, 10, 10, 20, 20, 25, 30, 30, 30, 40, 50]

#l9 = ["Banana", "Orange", "Apple","MAngo","Grapes"]
# # l9.reverse()
# # print(l9)   # ['Grapes', 'MAngo', 'Apple', 'Orange', 'Banana']
#l9.sort()
# print(l9)   # ['Apple', 'Banana', 'Grapes', 'MAngo', 'Orange']
#l9.sort(reverse=True)
#print(l9)      # ['Orange', 'MAngo', 'Grapes', 'Banana', 'Apple']

# 11. copy():

# l10 = [10,20,30,30,50,60,50,20,10,40]
# l11=l10.copy()
# print(l11)       # [10, 20, 30, 30, 50, 60, 50, 20, 10, 40]

# 12. len():

# l12 = [10,20,30,30,50,60,50,20,10,40]
# print(len(l12))  # 10

# 13. min():

# l13 = [10,20,30,30,50,60,50,20,10,40]
# print(min(l13))   # 10

# 14.max():

# l14 = [10,20,30,30,50,60,50,20,10,40]
# print(max(l14))  # 60

# 15. sum():

# l15 = [10,20,30,30,50,60,50,20,10,40]
# print(sum(l15))    # 320

# del();

# l16 = [10,20,30,30,50,60,50,20,10,40]
# del l16[0]
# print(l16)  # [20, 30, 30, 50, 60, 50, 20, 10, 40]

# del l16
# print(l16)   # NameError: name 'l16' is not defined

