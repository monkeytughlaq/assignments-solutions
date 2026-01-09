from server_py.models.types import Order, OrderStatus, OrderStyle
from typing import Optional, Dict, List
from datetime import datetime
import uuid


class OrderService:
    def __init__(self):
        self.orders: Dict[str, Order] = {}

    def place_order(self, order_request: dict) -> Order:
        # Validation
        quantity = order_request.get('quantity', 0)
        if quantity <= 0:
            raise ValueError('Quantity must be greater than 0')

        style = order_request.get('style')
        price = order_request.get('price')
        
        if style == OrderStyle.LIMIT and (not price or price <= 0):
            raise ValueError('Price must be greater than 0 for LIMIT orders')

        # Create order
        order = Order(
            id=str(uuid.uuid4()),
            symbol=order_request['symbol'],
            type=order_request['type'],
            style=style,
            quantity=quantity,
            price=price,
            status=OrderStatus.NEW,
            filledQuantity=0,
            timestamp=datetime.now()
        )

        self.orders[order.id] = order

        # Simulate transition to PLACED immediately
        order.status = OrderStatus.PLACED

        return order

    def get_order(self, order_id: str) -> Optional[Order]:
        return self.orders.get(order_id)

    def get_all_orders(self) -> List[Order]:
        return list(self.orders.values())

    def update_order(self, order: Order) -> None:
        self.orders[order.id] = order
