from fastapi import FastAPI,HTTPException,status
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000},
    {"id": 3, "name": "Màn hình", "price": 400000}

]
class CreateProduct(BaseModel):
    name: str = Field(...,min_length=1,description="Tên sản phẩm không được rỗng")
    price:float =Field(...,gt=0,description="Giá sản phẩm phải lớn hơn 0")

class UpdateStudent(BaseModel):
    name: str = Field(...,min_length=1,description="Tên sản phẩm không được rỗng")
    price:float =Field(...,gt=0,description="Giá sản phẩm phải lớn hơn 0")
    
#  get
@app.get('/products')
def get_products():
    return {
        "message": 'Thông tin sản phẩm',
        'data':products
    }
    
# post
@app.post('/products', status_code=status.HTTP_201_CREATED)
def create_product(product: CreateProduct):
    new_id = max([p["id"] for p in products], default=0) + 1
    new_product ={
        'id': new_id,
        'name': product.name,
        'price': product.price
    }
    products.append(new_product)
    return {
        "message": "Tạo thành công",
        "data": new_product
    }
  
#   delete 
@app.delete('/products/{product_id}')
def delete_product(product_id: int):
    for i, p in enumerate(products):
        if p["id"] == product_id:
            products.pop(i)
            return {"message": "Xóa thành công"}
            
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, 
        detail="Product not found"
    )

#  put
@app.put('/products/{product_id}')
def update_product(product_id:int, update_product = UpdateStudent):
    for i, p in enumerate(products):
        if p["id"] == product_id:
            p['name'] = update_product.name
            p['price'] = update_product.price
            return {
                'message': 'Cập nhật thành công!!!',
                'data': {
                    'id': product_id,
                    'name': update_product.name,
                    'price': update_product.price
                }
            }
    return{
        'message': 'Không tìm thấy ID sản phẩm cần cập nhật',
        'data': None
    }

@app.get('/products/{product_id}')
def get_product_by_id(product_id:int):
    found_product= next((p for p in products if p['id']==product_id),None)
    if found_product :
        return {
            'message':f"Thông tin sản phẩm {product_id}",
            'data': found_product
        }
    else:
        return {
            'message': "Không tìm thấy sản phẩm"
        }