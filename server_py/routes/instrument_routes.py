from fastapi import APIRouter
from server_py.services.instrument_service import InstrumentService

router = APIRouter()
instrument_service = InstrumentService()


@router.get("/")
async def get_instruments():
    instruments = instrument_service.get_all_instruments()
    return instruments
