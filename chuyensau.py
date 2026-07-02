from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, field_validator

app = FastAPI()
products_db = [
    {"id": 101, "name": "Bàn phím cơ", "stock": 5, "price": 1200000.0},
    {"id": 102, "name": "Chuột Gaming", "stock": 2, "price": 600000.0}
]
order_db = []
class order:
    id: int
    quatity: int
    @field_validator('quatity')
    def check_quantity(cls, i : int):
        if i < 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Số lượng mua phải lớn hơn 0"
            )
        return i

@app.post("/oders", status_code= status.HTTP_201_CREATED)
def create_order(order : order):
    product = None
    for i in products_db:
        if i["id"] == order.id:
            product = i
            break
    
    if product is None:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail="Sản phẩm không tồn tại"
        )
    if order.quatity <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Số lượng mua phải lớn hơn 0"
        )
    if order.quatity >= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Không đủ số lượng trong kho"
        )
    product["stock"] -= order.quatity
    new_order = {
        "product_id" : order.id,
        "quantity": order.quatity
    }
    order_db.append(new_order)
    return{
        "message" : "Đặt hàng thành công",
        "order" : new_order
    }