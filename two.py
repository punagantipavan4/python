def verify(func):

    def inner(name):
        if name=="modi":
             print("modi is Prime minsiter")
        else:
             return func(name)
    return inner
@verify
def greet(name):
     print("hi",name,"GM")
greet("pavan")
greet("aruna")
greet("nanditha")
      