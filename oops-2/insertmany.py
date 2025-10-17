import requests
from pymongo import MongoClient
dbcon=MongoClient("mongodb://localhost:27017/")
resp=requests.get("https://dummyjson.com/products")
products_data=resp.json()
products=products_data["products"]
print(len(products))
# transfrom 
beauty_products=[]
for product in products:
    if product['category']=='beauty':
        beauty_products.append(product)
# load
dbcon=MongoClient('mongodb://localhost:27017/')
db=dbcon['dbone']
products_col=db['products']
products_col.insert_many(beauty_products)
