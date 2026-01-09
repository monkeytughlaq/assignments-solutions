import pytest
from server_py.services.portfolio_service import PortfolioService
from server_py.models.types import Trade, OrderType
from datetime import datetime


@pytest.fixture
def service():
    return PortfolioService()


class TestPortfolioService:
    def test_create_new_position_on_first_buy(self, service):
        """Should create new position on first buy"""
        trade = Trade(
            id='trade-1',
            orderId='order-1',
            symbol='RELIANCE',
            quantity=10,
            price=2450.50,
            timestamp=datetime.now(),
            side=OrderType.BUY
        )
        
        service.update_portfolio(trade)
        portfolio = service.get_portfolio()
        
        assert len(portfolio) == 1
        assert portfolio[0].symbol == 'RELIANCE'
        assert portfolio[0].quantity == 10
        assert portfolio[0].average_price == 2450.50
        assert portfolio[0].current_value == 24505

    def test_update_average_price_on_additional_buy(self, service):
        """Should update average price on additional buy"""
        trade1 = Trade(
            id='trade-1',
            orderId='order-1',
            symbol='RELIANCE',
            quantity=10,
            price=2400,
            timestamp=datetime.now(),
            side=OrderType.BUY
        )
        
        trade2 = Trade(
            id='trade-2',
            orderId='order-2',
            symbol='RELIANCE',
            quantity=10,
            price=2600,
            timestamp=datetime.now(),
            side=OrderType.BUY
        )
        
        service.update_portfolio(trade1)
        service.update_portfolio(trade2)
        portfolio = service.get_portfolio()
        
        assert portfolio[0].quantity == 20
        assert portfolio[0].average_price == 2500  # (10*2400 + 10*2600) / 20

    def test_reduce_quantity_on_sell(self, service):
        """Should reduce quantity on sell"""
        buy_trade = Trade(
            id='trade-1',
            orderId='order-1',
            symbol='RELIANCE',
            quantity=10,
            price=2450.50,
            timestamp=datetime.now(),
            side=OrderType.BUY
        )
        
        sell_trade = Trade(
            id='trade-2',
            orderId='order-2',
            symbol='RELIANCE',
            quantity=5,
            price=2500,
            timestamp=datetime.now(),
            side=OrderType.SELL
        )
        
        service.update_portfolio(buy_trade)
        service.update_portfolio(sell_trade)
        portfolio = service.get_portfolio()
        
        assert portfolio[0].quantity == 5
        assert portfolio[0].average_price == 2450.50  # Average price should not change on sell

    def test_remove_position_when_quantity_becomes_zero(self, service):
        """Should remove position when quantity becomes 0"""
        buy_trade = Trade(
            id='trade-1',
            orderId='order-1',
            symbol='RELIANCE',
            quantity=10,
            price=2450.50,
            timestamp=datetime.now(),
            side=OrderType.BUY
        )
        
        sell_trade = Trade(
            id='trade-2',
            orderId='order-2',
            symbol='RELIANCE',
            quantity=10,
            price=2500,
            timestamp=datetime.now(),
            side=OrderType.SELL
        )
        
        service.update_portfolio(buy_trade)
        service.update_portfolio(sell_trade)
        portfolio = service.get_portfolio()
        
        assert len(portfolio) == 0

    def test_get_portfolio_initially_empty(self, service):
        """Should return empty array initially"""
        portfolio = service.get_portfolio()
        
        assert portfolio == []
