class Account:
    min_bal=500
    def __init__(self,id,name,amount):
     self.acc_id=id
     self.acc_name=name
     self.acc_Bal=amount
    def open_account(self):
        print("account opened succcessfully ")
a1=Account(101,'rg',5000)
a2=Account(102,'pg',15000)
a3=Account(103,'sg',50000)
print(a1.__dict__)
print(a2.__dict__)
print(a3.__dict__)