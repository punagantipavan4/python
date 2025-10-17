fp=None

try:
    fp=open('abc.txt','r')
except FileNotFoundError as err:
    print(err)
    fp=open('default.txt','r')
    data=fp.read()
    print(data)


finally:
 fp.close()