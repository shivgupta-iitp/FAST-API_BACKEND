from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn


app = FastAPI(
    title="CRUD Demo API",
)


# =========================
# PRODUCT MODEL
# =========================

class Product(BaseModel):
    name: str
    price: float


# =========================
# FAKE DATABASE
# =========================

products = {
    1: {"name": "Laptop", "price": 50000},
    2: {"name": "Mouse", "price": 1000},
}


# =========================
# HOME
# =========================

@app.get("/")
def home():
    return {"message": "Welcome to the CRUD API!"}


# =========================
# READ ALL PRODUCTS
# =========================

@app.get("/products")
def get_products():
    return products


# =========================
# READ ONE PRODUCT
# =========================

@app.get("/products/{product_id}")
def get_product(product_id: int):

    if product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return products[product_id]


# =========================
# CREATE PRODUCT
# =========================

@app.post("/products/{product_id}")
def create_product(product_id: int, product: Product):

    if product_id in products:
        raise HTTPException(
            status_code=400,
            detail="Product already exists"
        )

    products[product_id] = product.model_dump()

    return {
        "message": "Product created successfully",
        "product": products[product_id]
    }


# =========================
# UPDATE PRODUCT
# =========================

@app.put("/products/{product_id}")
def update_product(product_id: int, product: Product):

    if product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    products[product_id] = product.model_dump()

    return {
        "message": "Product updated successfully",
        "product": products[product_id]
    }



# =========================
# DELETE PRODUCT
# =========================

@app.delete("/products/{product_id}")
def delete_product(product_id: int):

    if product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    deleted_product = products.pop(product_id)

    return {
        "message": "Product deleted successfully",
        "product": deleted_product
    }




# # =========================
# # RUN SERVER
# # =========================

if __name__ == "__main__":
    uvicorn.run(
        "crud_demo:app",
        host="127.0.0.1",
        port=8080,
        reload=True
    )