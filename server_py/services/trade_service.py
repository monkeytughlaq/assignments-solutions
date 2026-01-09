from server_py.models.types import Trade, Order
from typing import List
from datetime import datetime
import uuid


class TradeService:
    def __init__(self):
        self.trades: List[Trade] = []

    def record_trade(self, order: Order, price: float, quantity: int) -> Trade:
        trade = Trade(
            id=str(uuid.uuid4()),
            orderId=order.id,
            symbol=order.symbol,
            quantity=quantity,
            price=price,
            timestamp=datetime.now(),
            side=order.type
        )
        self.trades.append(trade)
        return trade

    def get_all_trades(self) -> List[Trade]:
        return self.trades
