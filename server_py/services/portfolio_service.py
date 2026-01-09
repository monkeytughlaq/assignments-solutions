from server_py.models.types import PortfolioPosition, Trade, OrderType
from typing import Dict, List


class PortfolioService:
    def __init__(self):
        self.holdings: Dict[str, PortfolioPosition] = {}

    def update_portfolio(self, trade: Trade) -> None:
        current_position = self.holdings.get(trade.symbol)
        
        if not current_position:
            current_position = PortfolioPosition(
                symbol=trade.symbol,
                quantity=0,
                averagePrice=0.0,
                currentValue=0.0
            )

        if trade.side == OrderType.BUY:
            total_cost = (current_position.quantity * current_position.average_price) + (trade.quantity * trade.price)
            new_quantity = current_position.quantity + trade.quantity
            current_position.average_price = total_cost / new_quantity if new_quantity > 0 else 0.0
            current_position.quantity = new_quantity
        else:  # SELL
            # For SELL, average price doesn't change, just quantity reduces
            # Realized P&L would be calculated here in a full system
            current_position.quantity -= trade.quantity

        # Update current value based on the trade price (as a proxy for LTP)
        current_position.current_value = current_position.quantity * trade.price

        # Remove if quantity is 0
        if current_position.quantity == 0:
            if trade.symbol in self.holdings:
                del self.holdings[trade.symbol]
        else:
            self.holdings[trade.symbol] = current_position

    def get_portfolio(self) -> List[PortfolioPosition]:
        return list(self.holdings.values())

    def refresh_portfolio_values(self, prices: Dict[str, float]) -> None:
        """Update portfolio values with latest prices from Instrument Service"""
        for position in self.holdings.values():
            ltp = prices.get(position.symbol)
            if ltp:
                position.current_value = position.quantity * ltp
