# fp=open('abc.txt','r')
# print(fp.__dict__) #{'mode': 'r'}
# data=fp.readlines() #['Kalikiri is a town in Annamayya district of Andhra Pradesh state in India. It is the Mandal headquarters of Kalikiri Area.[1]\n', '\n', 'Educational institutes']
# data=fp.readline(5)   #Kalik
# print (data)

#read abc.txt and write in new file ie data.txt 
fp1=open('abc.txt','r')
data=fp1.read()
fp2=open('data.txt','w')
fp2.write(data)
print("new file created and written success")
fp1.close()
fp2.close()
