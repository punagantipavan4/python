import json
fp=open("emp.json","r")
employees=json.load(fp)

for emp in employees:
    if emp["avail"]=="true":
        print(emp['ename'])

