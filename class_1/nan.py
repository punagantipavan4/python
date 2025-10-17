# # nan type data type 
# # using data type 
a=100
print(type(a))
a=None
print(type(a))
# # <class 'int'>
# # <class 'NoneType'>

# function is not anywhere
def login():
    return True


print(login())         #True
print(type(login()))   #<class,bool>

def login():
    pass


print(login())         #pass
print(type(login()))   #<class,none type>
