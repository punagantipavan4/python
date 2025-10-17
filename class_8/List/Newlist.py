unames=["rahul","sonica","priyanaka","modi","amith","rajini"]
enames=[]
for uname in unames:
     enames.append(uname.upper())
print(unames)
print(enames)
# using map method function 
unames=["rahul","sonica","priyanaka","modi","amith","rajini"]
def addplusone(names):
    return(names)
map_obj=map(addplusone,unames)
new_names=list(map_obj)
print(new_names)
# output:['rahul', 'sonica', 'priyanaka', 'modi', 'amith', 'rajini']
    