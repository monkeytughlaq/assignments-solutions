import pytest
from server_py.services.order_service import OrderService
from server_py.models.types import OrderType, OrderStyle, OrderStatus


@pytest.fixture
def service():
    return OrderService()


class TestOrderService:
    def test_place_market_order_successfully(self, service):
        """Should create a new MARKET order successfully"""
        order = service.place_order({
            'symbol': 'RELIANCE',
            'type': OrderType.BUY,
            'style': OrderStyle.MARKET,
            'quantity': 10
        })
        
        assert order is not None
        assert order.id is not None
        assert order.symbol == 'RELIANCE'
        assert order.type == OrderType.BUY
        assert order.style == OrderStyle.MARKET
        assert order.quantity == 10
        assert order.status == OrderStatus.PLACED
        assert order.filled_quantity == 0

    def test_place_limit_order_with_price(self, service):
        """Should create a LIMIT order with price"""
        order = service.place_order({
            'symbol': 'TCS',
            'type': OrderType.SELL,
            'style': OrderStyle.LIMIT,
            'quantity': 5,
            'price': 3500
        })
        
        assert order is not None
        assert order.price == 3500
        assert order.style == OrderStyle.LIMIT

    def test_place_order_invalid_quantity_zero(self, service):
        """Should throw error for quantity <= 0"""
        with pytest.raises(ValueError, match='Quantity must be greater than 0'):
            service.place_order({
                'symbol': 'RELIANCE',
                'type': OrderType.BUY,
                'style': OrderStyle.MARKET,
                'quantity': 0
            })

    def test_place_limit_order_without_price(self, service):
        """Should throw error for LIMIT order without price"""
        with pytest.raises(ValueError, match='Price must be greater than 0 for LIMIT orders'):
            service.place_order({
                'symbol': 'RELIANCE',
                'type': OrderType.BUY,
                'style': OrderStyle.LIMIT,
                'quantity': 10
            })

    def test_place_limit_order_with_zero_price(self, service):
        """Should throw error for LIMIT order with price <= 0"""
        with pytest.raises(ValueError, match='Price must be greater than 0 for LIMIT orders'):
            service.place_order({
                'symbol': 'RELIANCE',
                'type': OrderType.BUY,
                'style': OrderStyle.LIMIT,
                'quantity': 10,
                'price': 0
            })

    def test_get_order_by_id(self, service):
        """Should retrieve an existing order by ID"""
        placed = service.place_order({
            'symbol': 'INFY',
            'type': OrderType.BUY,
            'style': OrderStyle.MARKET,
            'quantity': 15
        })
        
        retrieved = service.get_order(placed.id)
        
        assert retrieved is not None
        assert retrieved.id == placed.id

    def test_get_order_non_existent(self, service):
        """Should return None for non-existent order ID"""
        order = service.get_order('non-existent-id')
        
        assert order is None

    def test_update_order(self, service):
        """Should update order status"""
        order = service.place_order({
            'symbol': 'RELIANCE',
            'type': OrderType.BUY,
            'style': OrderStyle.MARKET,
            'quantity': 10
        })
        
        order.status = OrderStatus.EXECUTED
        order.filled_quantity = 10
        service.update_order(order)
        
        updated = service.get_order(order.id)
        assert updated.status == OrderStatus.EXECUTED
        assert updated.filled_quantity == 10
