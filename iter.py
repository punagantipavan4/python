employees=[{'eid':101,'ename':'pavan','avail':True},
           {'eid':102,'ename':'naveen','avail':True},
           {'eid':103,'ename':'sunil','avail':True}
           ]
for emp in employees:
    print(emp['ename'])
    #while loop
i=0
while i<=len(employees)-1:
 print(employees[i]['ename'])
 i=i+1