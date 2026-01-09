import pytest
from server_py.services.instrument_service import InstrumentService


@pytest.fixture
def service():
    return InstrumentService()


class TestInstrumentService:
    def test_get_all_instruments(self, service):
        """Should return all hardcoded instruments"""
        instruments = service.get_all_instruments()
        
        assert instruments is not None
        assert isinstance(instruments, list)
        assert len(instruments) > 0

    def test_instruments_have_required_fields(self, service):
        """Should return instruments with required fields"""
        instruments = service.get_all_instruments()
        
        for instrument in instruments:
            assert hasattr(instrument, 'symbol')
            assert hasattr(instrument, 'exchange')
            assert hasattr(instrument, 'instrument_type')
            assert hasattr(instrument, 'last_traded_price')

    def test_get_instrument_by_symbol(self, service):
        """Should return a specific instrument by symbol"""
        instrument = service.get_instrument('RELIANCE')
        
        assert instrument is not None
        assert instrument.symbol == 'RELIANCE'
        assert instrument.exchange == 'NSE'

    def test_get_instrument_invalid_symbol(self, service):
        """Should return None for non-existent symbol"""
        instrument = service.get_instrument('INVALID_SYMBOL')
        
        assert instrument is None
