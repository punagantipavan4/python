from fastapi import FastAPI
from pydantic import BaseModel,Field,field_validator,ValidationError
app=FastAPI()
product=[]
class product(BaseModel):
      pname:str=Field(...,min_length=3,max_length=40)
      price:float=Field(...,ge=1000)
      quantity:int=Field(...,ge=1)
      info:str=Field(...,)
@field_validator('qty')
@classmethod
def check_qty(cls,qty:int)->int:
     if qty>100:
          raise ValueError("qty must be ...less than 100")
     return qty

@app.get("/")
def home_page():
     return{"msg":"application root request"}
'''
Usage:create new product
Api Url:http://127.0.0.1:8000/Api
Method type:post
Required feilds:pname,price,quantity,info
Access type:public
'''
@app.post("/api")
def Create_product(prod:product):
     print(prod)
     return{"msg":"new product created","product":prod}


#api url
#https://127.0.0.1:8000/api/products
@app.get("/api/products")
def get_products():
     return{"msg":"products"}

