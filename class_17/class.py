class Test:
    def m1(self):
        print("m1 Method-instance method")
    @classmethod
    def m2(cls):
        print("m2 Method-class method")
    @staticmethod
    def m3():
        print("m3 Method-static method")
t1=Test()
t2=Test()
t1.m1()
t1.m2()
t1.m3()

# m1 Method-instance method
# m2 Method-class method
# m3 Method-static method 