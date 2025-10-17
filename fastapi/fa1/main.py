from fastapi import FastAPI
app=FastAPI()
'''
Usage:Application root Request
API URL:http://127.0.0.1:8000/
Method Type:GET
Required Feilds: None
Access Type:Public
'''
@app.get("/")
def home_page():
    return{"MSG":"Application Root Request"}
