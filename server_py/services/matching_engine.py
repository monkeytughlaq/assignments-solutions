from server_py.models.types import Order, OrderStatus, OrderStyle
from server_py.services.instrument_service import InstrumentService
from server_py.services.order_service import OrderService
from server_py.services.trade_service import TradeService
from server_py.services.portfolio_service import PortfolioService


class MatchingEngine:
    def __init__(
        self,
        instrument_service: InstrumentService,
        order_service: OrderService,
        trade_service: TradeService,
        portfolio_service: PortfolioService
    ):
        self.instrument_service = instrument_service
        self.order_service = order_service
        self.trade_service = trade_service
        self.portfolio_service = portfolio_service

    def process_order(self, order: Order) -> None:
        instrument = self.instrument_service.get_instrument(order.symbol)
        if not instrument:
            return

        # Simple Simulation Logic:
        # 1. MARKET Orders: Execute immediately at LTP.
        # 2. LIMIT Orders:
        #    - BUY LIMIT: Execute if LTP <= limit price (stock is cheaper/equal to what buyer wants)
        #    - SELL LIMIT: Execute if LTP >= limit price (stock is worth more/equal than seller wants)
        #    - Always execute at LTP (better price for trader)
        #    - Otherwise, order stays PLACED.

        execution_price = 0.0
        should_execute = False

        if order.style == OrderStyle.MARKET:
            execution_price = instrument.last_traded_price
            should_execute = True
        elif order.style == OrderStyle.LIMIT and order.price:
            ltp = instrument.last_traded_price
            
            if order.type == "BUY":
                # BUY LIMIT: Execute only if current price (LTP) is at or below the limit price
                # This means the stock is available at a price the buyer is willing to pay
                if ltp <= order.price:
                    execution_price = ltp  # Execute at the better (lower) price
                    should_execute = True
            elif order.type == "SELL":
                # SELL LIMIT: Execute only if current price (LTP) is at or above the limit price
                # This means the stock can be sold at a price the seller is willing to accept
                if ltp >= order.price:
                    execution_price = ltp  # Execute at the better (higher) price
                    should_execute = True

        if should_execute:
            # Execute Trade
            trade = self.trade_service.record_trade(order, execution_price, order.quantity)

            # Update Order
            order.status = OrderStatus.EXECUTED
            order.filled_quantity = order.quantity
            self.order_service.update_order(order)

            # Update Portfolio
            self.portfolio_service.update_portfolio(trade)
