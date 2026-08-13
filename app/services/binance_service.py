import httpx
from decimal import Decimal
from datetime import datetime
from typing import List, Optional
from app.core.config import get_settings
from app.core.exceptions import BinanceServiceError, SymbolNotFoundError
from app.domain.interfaces import IExchangeClient


class BinanceClient(IExchangeClient):
    def __init__(self):
        self.settings = get_settings()
        self._client = None

    async def _get_client(self) -> httpx.AsyncClient:
        if self._client is None:
            self._client = httpx.AsyncClient(
                base_url=self.settings.BINANCE_API_URL,
                timeout=self.settings.REQUEST_TIMEOUT
            )
        return self._client

    async def _request(self, endpoint: str, params: dict = None) -> dict:
        client = await self._get_client()
        response = await client.get(endpoint, params=params)
        response.raise_for_status()
        return response.json()

    async def fetch_price(self, symbol: str) -> Optional[dict]:
        try:
            params = {"symbol": symbol.upper()}
            data = await self._request("/api/v3/ticker/price", params)
            return data
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                raise SymbolNotFoundError(symbol)
            raise BinanceServiceError(f"Failed to fetch price: {str(e)}")
        except Exception as e:
            raise BinanceServiceError(f"Binance client error: {str(e)}")

    async def fetch_ticker(self, symbol: str) -> Optional[dict]:
        try:
            params = {"symbol": symbol.upper()}
            data = await self._request("/api/v3/ticker/24hr", params)
            return data
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                raise SymbolNotFoundError(symbol)
            raise BinanceServiceError(f"Failed to fetch ticker: {str(e)}")
        except Exception as e:
            raise BinanceServiceError(f"Binance client error: {str(e)}")

    async def fetch_klines(
        self,
        symbol: str,
        interval: str,
        limit: int
    ) -> List[dict]:
        try:
            params = {
                "symbol": symbol.upper(),
                "interval": interval,
                "limit": limit
            }
            data = await self._request("/api/v3/klines", params)
            return data
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                raise SymbolNotFoundError(symbol)
            raise BinanceServiceError(f"Failed to fetch klines: {str(e)}")
        except Exception as e:
            raise BinanceServiceError(f"Binance client error: {str(e)}")

    async def fetch_trades(self, symbol: str, limit: int) -> List[dict]:
        try:
            params = {"symbol": symbol.upper(), "limit": limit}
            data = await self._request("/api/v3/trades", params)
            return data
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                raise SymbolNotFoundError(symbol)
            raise BinanceServiceError(f"Failed to fetch trades: {str(e)}")
        except Exception as e:
            raise BinanceServiceError(f"Binance client error: {str(e)}")

    async def close(self):
        if self._client:
            await self._client.aclose()