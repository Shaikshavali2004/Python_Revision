# How to convert local variable to global variable?

# By using global keyword

a =10
def Sum():
    print(a)
    
    def Add():
        global b
        b=20
        print(a+b)
        
    def Add1():
        a=30
        print(a+b)
        
    Add()  # 30
    Add1() # 50
    
Sum()  # 10