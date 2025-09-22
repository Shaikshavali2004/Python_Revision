# 4. variable length arguments: (*)

# def Add(*a):
#     print(a)
    
# Add(10)
# Add(10,20)
# Add(10,20,30)
# Add(10,20,30,40)

#output:
    # (10,)
    # (10, 20)
    # (10, 20, 30)
    # (10, 20, 30, 40)
    
    
# def func(a, *b):
#     print(a,b)
    
# func(10)
# func(10,20)
# func(10,20,30)
# func(10,20,30,40)

#output:
    #   10 ()
    #   10 (20,)
    #   10 (20, 30)
    #   10 (20, 30, 40)
    
    
def fun1(*args, **kwargs):
    # print(args, kwargs)
    print(args)
    print(kwargs)
    
fun1(1, 2, 3,"hello", "world",name="Alice", age=30,city="New York", occupation="Engineer")

# output:
# (1, 2, 3, 'hello', 'world') {'name': 'Alice', 'age': 30, 'city': 'New York', 'occupation': 'Engineer'}

#output:
#   (1, 2, 3, 'hello', 'world')
#   {'name': 'Alice', 'age': 30, 'city': 'New York', 'occupation': 'Engineer'}