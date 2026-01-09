from server_py.models.types import Instrument, InstrumentType
from typing import Optional, List


class InstrumentService:
    def __init__(self):
        self.instruments: List[Instrument] = [
            Instrument(
                symbol="RELIANCE",
                exchange="NSE",
                instrumentType=InstrumentType.EQUITY,
                lastTradedPrice=2450.50
            ),
            Instrument(
                symbol="TCS",
                exchange="NSE",
                instrumentType=InstrumentType.EQUITY,
                lastTradedPrice=3200.00
            ),
            Instrument(
                symbol="INFY",
                exchange="NSE",
                instrumentType=InstrumentType.EQUITY,
                lastTradedPrice=1550.75
            ),
            Instrument(
                symbol="HDFCBANK",
                exchange="NSE",
                instrumentType=InstrumentType.EQUITY,
                lastTradedPrice=1600.00
            ),
            Instrument(
                symbol="NIFTY23JANFUT",
                exchange="NFO",
                instrumentType=InstrumentType.DERIVATIVE,
                lastTradedPrice=18050.00
            )
        ]

    def get_all_instruments(self) -> List[Instrument]:
        return self.instruments

    def get_instrument(self, symbol: str) -> Optional[Instrument]:
        return next((i for i in self.instruments if i.symbol == symbol), None)
