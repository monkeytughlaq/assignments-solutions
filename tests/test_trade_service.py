import pytest
from server_py.services.trade_service import TradeService
from server_py.services.order_service import OrderService
from server_py.models.types import OrderType, OrderStyle


@pytest.fixture
def trade_service():
    return TradeService()


@pytest.fixture
def order_service():
    return OrderService()


class TestTradeService:
    def test_record_trade(self, trade_service, order_service):
        """Should record a trade and return it"""
        order = order_service.place_order({
            'symbol': 'RELIANCE',
            'type': OrderType.BUY,
            'style': OrderStyle.MARKET,
            'quantity': 10
        })
        
        trade = trade_service.record_trade(order, 2450.50, 10)
        
        assert trade is not None
        assert trade.id is not None
        assert trade.order_id == order.id
        assert trade.symbol == 'RELIANCE'
        assert trade.quantity == 10
        assert trade.price == 2450.50
        assert trade.side == OrderType.BUY

    def test_get_all_trades(self, trade_service, order_service):
        """Should retrieve all trades"""
        order1 = order_service.place_order({
            'symbol': 'RELIANCE',
            'type': OrderType.BUY,
            'style': OrderStyle.MARKET,
            'quantity': 10
        })
        order2 = order_service.place_order({
            'symbol': 'TCS',
            'type': OrderType.SELL,
            'style': OrderStyle.MARKET,
            'quantity': 5
        })
        
        trade_service.record_trade(order1, 2450.50, 10)
        trade_service.record_trade(order2, 3200.00, 5)
        
        trades = trade_service.get_all_trades()
        
        assert len(trades) == 2
