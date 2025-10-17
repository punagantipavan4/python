from fastapi import FastAPI
app=FastAPI()

'''
Usage:Create new user
Api url::http://127.0.0.1:8000 
Method type:get
Required fields:uname,email,phonenumber
Access type:Public
'''
@app.get("/")
def home_page():
    return {"msg":"Application Root"}

'''
Usage:Create new user
Api url:http://127.0.0.1:8000
Method type:Post
Required fields:uname,email,phonenumber
Access type:Public
'''
@app.post("/create")
def create_users():
    return{"msg":"New users created"}


'''
Usage:fetch all user
Api url:http://127.0.0.1:8000
Method type:GET
Required files:None
Access type:Public
'''
@app.get("/Fetch")
def get_users():
    return{"msg":"Fetch all users"}


'''
Usage:update by user id 
Api url:http://127.0.0.1:8000
Method type:Update
Required files:uname,email,phonenumber
Access type:Public
'''
@app.put("/update/{uid}")
def update_user(uid):
    print(uid)
    return{"msg":"User updated","uid":uid}

'''
Usage:delete user by uid
Api URL:http://127.0.0.1:8000/delete/101
Method type:Delete
Required feilds:None
Access type:public
'''
@app.delete("delete/{uid}")
def delete_user(uid:int):
    return{"msg":"User deleted",'uid':uid}