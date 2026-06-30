from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

products = [
    {
        "id": 1,
        "code": "SP001",
        "name": "Laptop Dell",
        "price": 15000000,
        "stock": 10
    },
    {
        "id": 2,
        "code": "SP002",
        "name": "Mouse Logitech",
        "price": 350000,
        "stock": 50
    }
]

class ProductCreate(BaseModel):
    code: str
    name: str
    price: float
    stock: int

# Cấu hình status_code=201 tại đây để trả về 201 Created khi thành công
@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    

    if any(p["code"] == product.code for p in products):
        raise HTTPException(status_code=400, detail="Mã sản phẩm đã tồn tại.")

    # 2. Nếu chưa tồn tại, tiến hành tạo sản phẩm mới
    new_product = {
        "id": len(products) + 1,
        "code": product.code,
        "name": product.name,
        "price": product.price,
        "stock": product.stock
    }
    
    # 3. Lưu vào danh sách
    products.append(new_product)
    
    # 4. Trả về kết quả thành công
    return {
        "message": "Create product successfully",
        "data": new_product
    }