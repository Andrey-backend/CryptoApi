from typing import List
from fastapi import APIRouter, Depends, Query
from app.domain.models import (
    CryptoPrice,
    TickerData,
    KlineData,
    AggregateTrade,
    PriceResponse,
    TickerResponse,
    PricesListResponse,
    KlineResponse,
    TradesResponse
)
from app.domain.interfaces import ICryptoService
from app.api.dependencies import get_crypto_service
from app.core.exceptions import ValidationError

router = APIRouter()


@router.get("/price/{symbol}", response_model=PriceResponse)
async def get_price(
    symbol: str,
    service: ICryptoService = Depends(get_crypto_service)
):
    try:
        data = await service.get_price(symbol)
        return PriceResponse(success=True, data=data, error=None)
    except Exception as e:
        return PriceResponse(success=False, data=None, error=str(e))


@router.get("/prices", response_model=PricesListResponse)
async def get_prices(
    symbols: str = Query(..., description="Comma-separated symbols"),
    service: ICryptoService = Depends(get_crypto_service)
):
    try:
        symbol_list = [s.strip().upper() for s in symbols.split(",")]
        data = await service.get_prices(symbol_list)
        return PricesListResponse(success=True, data=data, error=None)
    except Exception as e:
        return PricesListResponse(success=False, data=[], error=str(e))


@router.get("/ticker/{symbol}", response_model=TickerResponse)
async def get_ticker(
    symbol: str,
    service: ICryptoService = Depends(get_crypto_service)
):
    try:
        data = await service.get_ticker(symbol)
        return TickerResponse(success=True, data=data, error=None)
    except Exception as e:
        return TickerResponse(success=False, data=None, error=str(e))


@router.get("/klines/{symbol}", response_model=KlineResponse)
async def get_klines(
    symbol: str,
    interval: str = Query("1h", description="1m, 5m, 1h, 4h, 1d, 1w"),
    limit: int = Query(100, ge=1, le=1000),
    service: ICryptoService = Depends(get_crypto_service)
):
    try:
        data = await service.get_klines(symbol, interval, limit)
        return KlineResponse(success=True, data=data, error=None)
    except Exception as e:
        return KlineResponse(success=False, data=[], error=str(e))


@router.get("/trades/{symbol}", response_model=TradesResponse)
async def get_trades(
    symbol: str,
    limit: int = Query(100, ge=1, le=1000),
    service: ICryptoService = Depends(get_crypto_service)
):
    try:
        data = await service.get_trades(symbol, limit)
        return TradesResponse(success=True, data=data, error=None)
    except Exception as e:
        return TradesResponse(success=False, data=[], error=str(e))