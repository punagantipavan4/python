numbers=[10,20,30,40]
map_obj=map(lambda num:num+1,numbers)
print(list(map_obj))
# output:-[11, 21, 31, 41]
# single line map function
print(list(map(lambda x:x+1,[10,20,30,40])))
# output:-[11, 21, 31, 41]
