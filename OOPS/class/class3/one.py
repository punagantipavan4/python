class order:
    def __init__(self,orderid,details,price): 
     self.order_id=orderid
     self.details=details
     self.price=price
    def add_discount(self):
       self.discount=50
    @classmethod
    def check_avail(cls):
       cls.avail=True
    def get_orderedetails(self):
       print(self.details)

o1=order(11,"marker pen1",55)
o2=order(12,"marker pen 2",65)
o3=order(13,"marker pen 3",75)
o1.status="improved"
o3.status="delivered"

o1.add_discount()
o2.add_discount()
o1.check_avail()


print(o1.__dict__)
print(o2.__dict__)
print(o3.__dict__)
print(order.__dict__)
'''
inside class-using 
outside a class-using objetc name''' 
print(o1.details)
o3.get_orderedetails()
print(o2.details)
'''updating'''
o3.price=48
print(o3.price)
'''deleting'''
del o2.price
print(o2.__dict__)