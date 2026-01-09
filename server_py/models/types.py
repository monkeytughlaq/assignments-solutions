from pydantic import BaseModel, Field, ConfigDict
from enum import Enum
from datetime import datetime
from typing import Optional


class InstrumentType(str, Enum):
    EQUITY = "EQUITY"
    DERIVATIVE = "DERIVATIVE"


class Instrument(BaseModel):
    model_config = ConfigDict(populate_by_name=True, use_enum_values=True)
    
    symbol: str
    exchange: str
    instrument_type: InstrumentType = Field(alias="instrumentType")
    last_traded_price: float = Field(alias="lastTradedPrice")


class OrderType(str, Enum):
    BUY = "BUY"
    SELL = "SELL"


class OrderStyle(str, Enum):
    MARKET = "MARKET"
    LIMIT = "LIMIT"


class OrderStatus(str, Enum):
    NEW = "NEW"
    PLACED = "PLACED"
    EXECUTED = "EXECUTED"
    CANCELLED = "CANCELLED"
    REJECTED = "REJECTED"


class Order(BaseModel):
    model_config = ConfigDict(populate_by_name=True, use_enum_values=True)
    
    id: str
    symbol: str
    type: OrderType
    style: OrderStyle
    quantity: int
    price: Optional[float] = None
    status: OrderStatus
    filled_quantity: int = Field(alias="filledQuantity")
    timestamp: datetime


class Trade(BaseModel):
    model_config = ConfigDict(populate_by_name=True, use_enum_values=True)
    
    id: str
    order_id: str = Field(alias="orderId")
    symbol: str
    quantity: int
    price: float
    timestamp: datetime
    side: OrderType


class PortfolioPosition(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    
    symbol: str
    quantity: int
    average_price: float = Field(alias="averagePrice")
    current_value: float = Field(alias="currentValue")
