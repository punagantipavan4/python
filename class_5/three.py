# functions are four types they Are
# 1.postional argumnets 
# 2.keyword argumnets
# 3.default arguments
# 4.variable length arguments 
# 1.postional arguments 
def calc(a,b):
    print(a-b)
calc(100,200) #-100
calc(200,100) #100

# 2.keyword arguments
def calc(a,b):
    print(a-b)
calc(100,200) #-100
calc(b=200,a=100) #-100
# 3.default keyword
def calc(a,b,c=100):
    print(a+b+c)
calc(1,2,3) #6
calc(1,2)  #103
# 4.variable length arguments
def sum(a*b):
    print("a value:",a,""---"b value:",b)
sum(1,2)
sum(1,2,3)
sum(1,2,3)
sum(1,2,3)
sum(1,2,3)
sum(1,2,3)



