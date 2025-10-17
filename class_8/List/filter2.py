unames=['PAVAN', 'MAHESH', 'SURYA', 'RAHUL', 'SURESH']
new_users=[]

for uname in unames:
    if uname.startswith('R'):
        new_users.append(uname)
        print(uname)
        print(new_users)