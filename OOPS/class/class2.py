class account:
    def open_ac(self):
        print("Account opened")
    def deposit_account(self):
        print("Amount depostied successfully")
    def with_drawl(self):
        print("Amount withdrawl successfully")
    def get_bal(self):
        print("server BUSY")
    def close_acc(self):
        print("bal is -ve. please deposit more")

a1=account()
a2=account()

a1.open_ac()
a1.with_drawl()
a1.get_bal()
a1.deposit_account()