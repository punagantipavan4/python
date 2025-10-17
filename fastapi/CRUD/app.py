from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()
users=[]

'''
Usage: Application Root Request
API URL:http://127.0.0.1:8000/
Method Type:Get
Required Fields:None
'''
@app.get("/")
def home_page():
    return {'msg':"Application Home Page"}
'''
Usage:displaying all users
Api Url:http://127.0.0.1:8000/
Method type:Get
Required fields:None
'''
@app.get("/users")
def fetch_users():
    return{"messages":"displaying users"}
'''
Usage:Fetch all users 
Api Url:http://127.0.0.1:8000/
Method type:get
Required fields:uid,uname,loc
'''
app.get("/users")
def get_users():
    return users

class user (BaseModel):
    uid:int
    uname:str
    loc:str
'''
Usage:create new user
Api url:http://127.0.0.1:8000/
Method Type:Post
Required Fields:uid,uname,loc
'''
@app.post("/users")
def create_user(user:User):
    print(user)
    user.append(user)
    return{"msg":"New Created","user":"user"}



    