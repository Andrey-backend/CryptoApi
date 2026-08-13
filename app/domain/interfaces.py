from abc import ABC, abstractmethod
from typing import List, Optional
from app.domain.models import CryptoPrice, TickerData, KlineData, AggregateTrade


class ICryptoService(ABC):
    @abstractmethod
    async def get_price(self, symbol: str) -> Optional[CryptoPrice]:
        pass

    @abstractmethod
    async def get_prices(self, symbols: List[str]) -> List[CryptoPrice]:
        pass

    @abstractmethod
    async def get_ticker(self, symbol: str) -> Optional[TickerData]:
        pass

    @abstractmethod
    async def get_klines(
        self,
        symbol: str,
        interval: str,
        limit: int = 100
    ) -> List[KlineData]:
        pass

    @abstractmethod
    async def get_trades(
        self,
        symbol: str,
        limit: int = 100
    ) -> List[AggregateTrade]:
        pass


class IExchangeClient(ABC):
    @abstractmethod
    async def fetch_price(self, symbol: str) -> Optional[dict]:
        pass

    @abstractmethod
    async def fetch_ticker(self, symbol: str) -> Optional[dict]:
        pass

    @abstractmethod
    async def fetch_klines(
        self,
        symbol: str,
        interval: str,
        limit: int
    ) -> List[dict]:
        pass

    @abstractmethod
    async def fetch_trades(
        self,
        symbol: str,
        limit: int
    ) -> List[dict]:
        pass