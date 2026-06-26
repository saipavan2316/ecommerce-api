from pydantic import BaseModel


class DashboardResponse(BaseModel):
    total_users: int
    total_products: int
    total_orders: int
    total_revenue: float
    products_sold: int
    pending_orders: int
    completed_orders: int
    average_order_value: float