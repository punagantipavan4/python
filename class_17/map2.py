# map with function 
numbers=[3,4,5,6]
def addplus(num):
    return num+1
print(list(map(addplus,numbers)))
    
new_numbers2=[num+1 for num in numbers]
print(new_numbers2)