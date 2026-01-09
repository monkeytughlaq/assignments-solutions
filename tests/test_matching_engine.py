import pytest
from server_py.services.matching_engine import MatchingEngine
from server_py.services.instrument_service import InstrumentService
from server_py.services.order_service import OrderService
from server_py.services.trade_service import TradeService
from server_py.services.portfolio_service import PortfolioService
from server_py.models.types import OrderType, OrderStyle, OrderStatus


@pytest.fixture
def services():
    instrument_service = InstrumentService()
    order_service = OrderService()
    trade_service = TradeService()
    portfolio_service = PortfolioService()
    matching_engine = MatchingEngine(
        instrument_service,
        order_service,
        trade_service,
        portfolio_service
    )
    return {
        'matching_engine': matching_engine,
        'instrument_service': instrument_service,
        'order_service': order_service,
        'trade_service': trade_service,
        'portfolio_service': portfolio_service
    }


class TestMatchingEngineMarketOrders:
    def test_execute_market_buy_order_at_ltp(self, services):
        """Should execute MARKET BUY order immediately at LTP"""
        order = services['order_service'].place_order({
            'symbol': 'RELIANCE',
            'type': OrderType.BUY,
            'style': OrderStyle.MARKET,
            'quantity': 10
        })
        
        services['matching_engine'].process_order(order)
        
        assert order.status == OrderStatus.EXECUTED
        assert order.filled_quantity == 10
        
        trades = services['trade_service'].get_all_trades()
        assert len(trades) == 1
        assert trades[0].price == 2450.50  # LTP of RELIANCE
        
        portfolio = services['portfolio_service'].get_portfolio()
        assert portfolio[0].quantity == 10

    def test_execute_market_sell_order_immediately(self, services):
        """Should execute MARKET SELL order immediately"""
        # First buy to have holdings
        buy_order = services['order_service'].place_order({
            'symbol': 'RELIANCE',
            'type': OrderType.BUY,
            'style': OrderStyle.MARKET,
            'quantity': 10
        })
        services['matching_engine'].process_order(buy_order)
        
        # Now sell
        sell_order = services['order_service'].place_order({
            'symbol': 'RELIANCE',
            'type': OrderType.SELL,
            'style': OrderStyle.MARKET,
            'quantity': 5
        })
        services['matching_engine'].process_order(sell_order)
        
        assert sell_order.status == OrderStatus.EXECUTED
        
        portfolio = services['portfolio_service'].get_portfolio()
        assert portfolio[0].quantity == 5


class TestMatchingEngineLimitOrders:
    def test_execute_buy_limit_order_if_price_gte_ltp(self, services):
        """Should execute BUY LIMIT order if LTP <= limit price, and execute at LTP"""
        order = services['order_service'].place_order({
            'symbol': 'RELIANCE',  # LTP: 2450.50
            'type': OrderType.BUY,
            'style': OrderStyle.LIMIT,
            'quantity': 10,
            'price': 2500  # Above LTP - marketable (willing to pay up to 2500)
        })
        
        services['matching_engine'].process_order(order)
        
        assert order.status == OrderStatus.EXECUTED
        # Should execute at LTP (2450.50), not at limit price (2500)
        trades = services['trade_service'].get_all_trades()
        assert len(trades) == 1
        assert trades[0].price == 2450.50  # Executed at better (lower) price

    def test_not_execute_buy_limit_order_if_price_lt_ltp(self, services):
        """Should NOT execute BUY LIMIT order if price < LTP"""
        order = services['order_service'].place_order({
            'symbol': 'RELIANCE',  # LTP: 2450.50
            'type': OrderType.BUY,
            'style': OrderStyle.LIMIT,
            'quantity': 10,
            'price': 2400  # Below LTP - not marketable
        })
        
        services['matching_engine'].process_order(order)
        
        assert order.status == OrderStatus.PLACED  # Should stay PLACED

    def test_execute_sell_limit_order_if_price_lte_ltp(self, services):
        """Should execute SELL LIMIT order if LTP >= limit price, and execute at LTP"""
        order = services['order_service'].place_order({
            'symbol': 'RELIANCE',  # LTP: 2450.50
            'type': OrderType.SELL,
            'style': OrderStyle.LIMIT,
            'quantity': 10,
            'price': 2400  # Below LTP - marketable for sell (willing to accept 2400+)
        })
        
        services['matching_engine'].process_order(order)
        
        assert order.status == OrderStatus.EXECUTED
        # Should execute at LTP (2450.50), not at limit price (2400)
        trades = services['trade_service'].get_all_trades()
        assert len(trades) == 1
        assert trades[0].price == 2450.50  # Executed at better (higher) price

    def test_not_execute_sell_limit_order_if_price_gt_ltp(self, services):
        """Should NOT execute SELL LIMIT order if price > LTP"""
        order = services['order_service'].place_order({
            'symbol': 'RELIANCE',  # LTP: 2450.50
            'type': OrderType.SELL,
            'style': OrderStyle.LIMIT,
            'quantity': 10,
            'price': 5000  # Way above LTP
        })
        
        services['matching_engine'].process_order(order)
        
        assert order.status == OrderStatus.PLACED  # Should stay PLACED


class TestMatchingEngineInvalidInstrument:
    def test_not_process_order_for_non_existent_instrument(self, services):
        """Should not process order for non-existent instrument"""
        order = services['order_service'].place_order({
            'symbol': 'RELIANCE',
            'type': OrderType.BUY,
            'style': OrderStyle.MARKET,
            'quantity': 10
        })
        
        # Manually set symbol to simulate a bug/edge case
        order.symbol = 'NONEXISTENT'
        
        services['matching_engine'].process_order(order)
        
        # Order should remain unchanged
        assert order.status == OrderStatus.PLACED
        assert len(services['trade_service'].get_all_trades()) == 0
