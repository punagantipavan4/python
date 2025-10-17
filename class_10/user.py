def user_module():
    def login():
        print("login")
    def logout():
        print("logout")
    login()
    logout()
    return 100
x=user_module()
print(x)
