from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

VALID_STATUS = ["PENDING", "SHIPPING", "DELIVERED"]


class StatusUpdate(BaseModel):
    status: str

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    if order is None:
            raise HTTPException(
                status_code=404,
                detail="Order not found"
            )

    return order

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    order = next((o for o in orders_db if o["id"] == order_id), None)

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )
    
        
    if data.status not in VALID_STATUS:
        raise HTTPException(
            status_code=400,
            detail="Trạng thái không hợp lệ"
        )
    order["status"] = data.status
        

    return {
        "message": "Cập nhật thành công",
        "data": order
    }

"""
-> test case 1: PUT /orders/999/status với status="SHIPPING"
-> ta thấy luồng chạy hiện tại order = None -> đến đây không dừng chương trình mà 
tiếp tục chạy đến if data.status not in ["PENDING", "SHIPPING", "DELIVERED"]:SHIPPING
tiếp tục chạy và nhận giá trị cuối cùng order = null   -> mã code là 200 hợp lệ trong khi 
đáng lẽ ra phải là 404 not found 


"""