def outer():
    print("Outer Function")

    def inner():
        pass

outer()   # Outer Function
inner()   # NameError: name 'inner' is not defined. Did you mean: 'iter'?

# we cannot access inner function directly from outside a function. It gives an error called NameError.