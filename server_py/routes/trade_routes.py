from fastapi import APIRouter
from server_py.services.trade_service import TradeService

router = APIRouter()
trade_service = TradeService()


@router.get("/")
async def get_trades():
    trades = trade_service.get_all_trades()
    return trades
