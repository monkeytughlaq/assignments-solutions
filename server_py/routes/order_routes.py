from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from server_py.services.order_service import OrderService
from server_py.services.instrument_service import InstrumentService
from server_py.services.matching_engine import MatchingEngine
from server_py.routes.trade_routes import trade_service
from server_py.routes.portfolio_routes import portfolio_service

router = APIRouter()
order_service = OrderService()
instrument_service = InstrumentService()

# Initialize Matching Engine with services
matching_engine = MatchingEngine(
    instrument_service,
    order_service,
    trade_service,
    portfolio_service
)


class OrderRequest(BaseModel):
    symbol: str
    type: str
    style: str
    quantity: int
    price: Optional[float] = None


@router.post("/")
async def place_order(order_request: OrderRequest):
    try:
        # Basic validation
        if not order_request.symbol or not order_request.type or not order_request.style or not order_request.quantity:
            raise HTTPException(status_code=400, detail="Missing mandatory fields")

        if not instrument_service.get_instrument(order_request.symbol):
            raise HTTPException(status_code=400, detail="Invalid Instrument Symbol")

        order = order_service.place_order({
            'symbol': order_request.symbol,
            'type': order_request.type,
            'style': order_request.style,
            'quantity': order_request.quantity,
            'price': order_request.price
        })

        # Run Matching Engine
        matching_engine.process_order(order)

        return order
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{order_id}")
async def get_order(order_id: str):
    order = order_service.get_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order
