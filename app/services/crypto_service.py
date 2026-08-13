from decimal import Decimal
from datetime import datetime
from typing import List, Optional
from app.domain.interfaces import ICryptoService, IExchangeClient
from app.domain.models import CryptoPrice, TickerData, KlineData, AggregateTrade


class CryptoService(ICryptoService):
    def __init__(self, exchange_client: IExchangeClient):
        self._client = exchange_client

    async def get_price(self, symbol: str) -> Optional[CryptoPrice]:
        data = await self._client.fetch_price(symbol)
        return CryptoPrice(
            symbol=data["symbol"],
            price=Decimal(data["price"]),
            timestamp=datetime.now()
        )

    async def get_prices(self, symbols: List[str]) -> List[CryptoPrice]:
        prices = []
        for symbol in symbols:
            try:
                price = await self.get_price(symbol)
                prices.append(price)
            except Exception:
                continue
        return prices

    async def get_ticker(self, symbol: str) -> Optional[TickerData]:
        data = await self._client.fetch_ticker(symbol)
        return TickerData(
            symbol=data["symbol"],
            price=Decimal(data["lastPrice"]),
            volume=Decimal(data["volume"]),
            high_24h=Decimal(data["highPrice"]),
            low_24h=Decimal(data["lowPrice"]),
            change_24h=Decimal(data["priceChangePercent"]),
            timestamp=datetime.now()
        )

    async def get_klines(
        self,
        symbol: str,
        interval: str,
        limit: int = 100
    ) -> List[KlineData]:
        data = await self._client.fetch_klines(symbol, interval, limit)
        return [
            KlineData(
                symbol=symbol,
                interval=interval,
                open_time=datetime.fromtimestamp(k[0] / 1000),
                open_price=Decimal(k[1]),
                high_price=Decimal(k[2]),
                low_price=Decimal(k[3]),
                close_price=Decimal(k[4]),
                volume=Decimal(k[5])
            )
            for k in data
        ]

    async def get_trades(self, symbol: str, limit: int = 100) -> List[AggregateTrade]:
        data = await self._client.fetch_trades(symbol, limit)
        return [
            AggregateTrade(
                symbol=symbol,
                price=Decimal(t["price"]),
                quantity=Decimal(t["qty"]),
                trade_time=datetime.fromtimestamp(t["time"] / 1000),
                is_buyer_maker=t["isBuyerMaker"]
            )
            for t in data
        ]