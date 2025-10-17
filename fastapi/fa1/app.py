from fastapi import FastAPI
# create fast api
app=FastAPI()
'''
Usage:Home page
Api url:http://127.0.0.1:8000/
Method type:get
Required fields:None
Access type:public
'''
@app.get("/")   #In build method in fast api  
def home_page():
    return {"msg":"home page"  }
'''
Usage:about page
Api url:http://127.0.0.1:8000/
Method type:get
Required fields:None
Access type:public
'''

@app.get("/about")
def about_page():
    return{"msg":"about page"}
'''
Usage:contact page
Api url:http://127.0.0.1:8000/
Method type:get
Required fields:None
Access type:public
'''

@app.get("/contact")
def contact_page():
    return{"msg":"contact page"}
    