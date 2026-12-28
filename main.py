from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to the FastAPI application!"}

@app.get("/users")
def get_users():
    return [
        {"id": 1, "name": "alice:"},
        {"id": 2, "name": "bob:"},
        {"id": 3, "name": "charlie:"}
    ]
class Product(BaseModel):
    id:int
    name:str
    price:float

products: list[Product] = [
    Product(id=1, name="Product A", price=10.99),
    Product(id=2, name="Product B", price=19.99),
    Product(id=3, name="Product C", price=5.99)
]

@app.get("/products")
def get_products():
    return products

@app.post("/products")
def create_product(product: Product):
    products.append(product)
    return product

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for product in products:
        if product.id == product_id:
            products.remove(product)
            return {"message": f"Product with id {product_id} has been deleted."}
    raise HTTPException(status_code=404, detail=f"Product with id {product_id} not found.")


@app.get("/products/{id}")
def get_product(id: int):
    for product in products:
        if product.id == id:
            return product

    raise HTTPException(status_code=404, detail=f"Product with id {id} not found.")

@app.get("/search/products")
def search_products(name: str):
    result = []
    for product in products:
        if name.lower() in product.name.lower():
            result.append(product)

    return result