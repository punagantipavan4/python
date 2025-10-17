import requests,mysql.connector,json,csv
# Extract data
response_data=requests.get("http://dummyjson.com/users")
users=response_data.json["users"]
# transform 
new_users=[]
for user in users:
    new_users.append((user["id"],
                      user["username"],
                      user ["email"],
                      user["gender"]
                      ))
print(new_users)
# load
dbcon=None
try:
    dbcon=mysql.connector.connect(host="localhost",user="root",password="root",database="onedb")
    cursor=dbcon.cursor()
    sql_st='''
           insert into users values()
           (%s,%s,%s,%s)
           '''
    cursor.ex



