from app.services.binance_service import BinanceClient
from app.services.crypto_service import CryptoService


async def get_crypto_service():
    client = BinanceClient()
    return CryptoService(client)