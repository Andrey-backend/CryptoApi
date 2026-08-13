from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from decimal import Decimal


class CryptoPrice(BaseModel):
    symbol: str
    price: Decimal
    timestamp: datetime


class TickerData(BaseModel):
    symbol: str
    price: Decimal
    volume: Decimal
    high_24h: Decimal
    low_24h: Decimal
    change_24h: Decimal
    timestamp: datetime


class KlineData(BaseModel):
    symbol: str
    interval: str
    open_time: datetime
    open_price: Decimal
    high_price: Decimal
    low_price: Decimal
    close_price: Decimal
    volume: Decimal


class AggregateTrade(BaseModel):
    symbol: str
    price: Decimal
    quantity: Decimal
    trade_time: datetime
    is_buyer_maker: bool


class PriceResponse(BaseModel):
    success: bool
    data: Optional[CryptoPrice]
    error: Optional[str]


class TickerResponse(BaseModel):
    success: bool
    data: Optional[TickerData]
    error: Optional[str]


class PricesListResponse(BaseModel):
    success: bool
    data: List[CryptoPrice]
    error: Optional[str]


class KlineResponse(BaseModel):
    success: bool
    data: List[KlineData]
    error: Optional[str]


class TradesResponse(BaseModel):
    success: bool
    data: List[AggregateTrade]
    error: Optional[str]