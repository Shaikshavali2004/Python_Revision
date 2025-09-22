# 3. Default arguments: 

# def Add(a,b,c):
#     print(a+b+c)
    
# Add(10,20,30)    # 60
# Add(10,20)       # TypeError: Add() missing 1 required positional argument: 'c'

def Add(a,b,c=20):
    print(a+b+c)
    
Add(10,20,30)    # 60
Add(10,20)       # 50
    
