def outer():
    print("outer function started!")
    def inner():
        print("INNER function")

        inner()
        inner()
outer()