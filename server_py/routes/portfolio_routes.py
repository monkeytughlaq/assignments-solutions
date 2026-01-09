from fastapi import APIRouter
from server_py.services.portfolio_service import PortfolioService
from server_py.services.instrument_service import InstrumentService

router = APIRouter()
portfolio_service = PortfolioService()
instrument_service = InstrumentService()


@router.get("/")
async def get_portfolio():
    # Optional: Refresh portfolio values with latest LTPs before returning
    instruments = instrument_service.get_all_instruments()
    prices = {i.symbol: i.last_traded_price for i in instruments}
    
    portfolio_service.refresh_portfolio_values(prices)
    
    portfolio = portfolio_service.get_portfolio()
    return portfolio
