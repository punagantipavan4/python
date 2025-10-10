try:
    a=int(input("Enter a first number"))
    b=int(input("Enter a second number"))
    print(a/b)
except ValueError as ve:
    print(ve)
except ZeroDivisionError as err:
    print(err)

print("GM")
