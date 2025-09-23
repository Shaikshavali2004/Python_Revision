a = 10
def outer():
    print(a)
    
    def inner1():
        b = 20
        
    def inner2():
        a = 30
        print(a + b)  # NameError: name 'b' is not defined
        
    inner1()
    inner2()
    
outer()  # 10


# We cannot access local varaibles from one function to another function. It as block level scope only.
# so, we get NameError.