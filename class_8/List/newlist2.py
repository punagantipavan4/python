# list and lambda 
unames=["pavan","mahesh","surya","rahul","suresh"]
new_users=list(map(lambda uname: uname.upper(),unames))
print(unames)
print(new_users)
# output:['PAVAN', 'MAHESH', 'SURYA', 'RAHUL', 'SURESH']
