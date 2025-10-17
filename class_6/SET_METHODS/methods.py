# methods in using loop   list:[]                     tuple:()                    set:{}
# duplicates                 l                        t                          not allowed 
# order                      l                        t                          not allowed
# indexing                   l                        t                          not allowed 
# itearte                    l(for while)             t                              for 
# mutabily                   l                      does not work                    set 

enames={"rg","sg","pg","rg","sg","pg"}
i=0
while i<=len(enames)-1:
    print(enames[i])
    i=(i+1)
# TypeError: 'set' object is not subscriptable    

