# from fastapi import FastAPI
# app = FastAPI()
# orders = [
#     {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
#     {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
#     {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
#     {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
# ]
# @app.get("/orders/status/{status}")
# def get_orders_by_status(status: str):
#     return orders

""" 
PHÂN TÍCH LỖI 
1. ENDPOINT HIỆN TẠI CÓ LÀ PARAMETER 
2. PATH PARAMETER HIỆN TẠI LÀ "status"
3. Khi gọi /orders/status/pending, biến status nhận giá trị là pending?
4. vì bấy kể người dùng truy cập vào bất cứ trạng thái
nào thì vẫn sẽ tẩ về một mảng cố định là orders 
5. dòng thứ 11 sẽ khiến API bỏ qua giá trị status

    SỬA CODE
"""
from fastapi import FastAPI
app = FastAPI()
orders: list[dict[str, int | str]] = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]
@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    result = [order for order in orders if order["status"] == status]
    if not result:
        return {
            "message": "Trạng thái đơn hàng không hợp lệ"
        }
    return result
