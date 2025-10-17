# dict:group of key values:pairs or grou of items & properiteis as one entity 
# # duplicates key are not allowed in dict 
# create    read   update   delete operations
# dict {}
# create dict object
d1={'eid':101,
    'ename':'pavan kumar',
    'esal':50000,
    'email':'pavan.klr234@gmail.com'
}
print(d1)
# read dict object 
print(d1['eid'])
print(d1['ename'])
print(d1['esal'])
print(d1['email'])

#update dict object 
d1['ename']='pavan kumar punaganti'
print(d1)

# delete dict object 
del d1['email']
print(d1)
      
