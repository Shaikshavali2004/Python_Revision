# Tuple methods:

# 1. count(): 
# 2. index():
# 3. len():
# 4. min():
# 5. max():
# 6. sum():
# 7. sorted():
# 8. tuple():


# 1. count(): 
#t2=(10,20,30,20,10,30,40,50,10.5)
# print(t2.count(30))  # 2

# enames = ("John", "David", "Alice", "Bob","Eva", "Alice","David")
# print(enames[1:])  #('David', 'Alice', 'Bob', 'Eva', 'Alice', 'David')
# print(enames.index('Alice'))  # 2
# print(enames.index('Alice',3))  # 5


# sorted():

enames = ("John", "David", "Alice", "Bob","Eva", "Alice","David")

# print(sorted(enames))  # ['Alice', 'Alice', 'Bob', 'David', 'David', 'Eva', 'John']
print(tuple(sorted(enames))) # ('Alice', 'Alice', 'Bob', 'David', 'David', 'Eva', 'John')