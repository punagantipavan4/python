def outer():
    print("outer function is not started!")
    def inner():
        print("Inner function")

        
    return inner ##returning inner function ref
    
result=outer()
print(type(result))    #class <'function'>
result()
result()