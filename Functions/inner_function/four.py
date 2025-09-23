a = 100   # global variable: It as access to get access by every function in entire file.
def outer():
    print(a)
    
    def inner1():
        print(a)
        
    def inner2():
        print(a)
        
    return inner1,inner2

result = outer()  # 100
print(result)     # (<function outer.<locals>.inner1 at 0x000002669BB31440>, <function outer.<locals>.inner2 at 0x000002669BD78B80>)