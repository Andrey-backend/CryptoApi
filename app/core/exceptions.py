from fastapi import HTTPException, status


class CryptoAPIException(HTTPException):
    def __init__(self, detail: str, status_code: int = status.HTTP_400_BAD_REQUEST):
        super().__init__(status_code=status_code, detail=detail)


class BinanceServiceError(CryptoAPIException):
    def __init__(self, detail: str = "Binance service error"):
        super().__init__(detail=detail, status_code=status.HTTP_503_SERVICE_UNAVAILABLE)


class SymbolNotFoundError(CryptoAPIException):
    def __init__(self, symbol: str):
        super().__init__(
            detail=f"Symbol '{symbol}' not found",
            status_code=status.HTTP_404_NOT_FOUND
        )


class ValidationError(CryptoAPIException):
    def __init__(self, detail: str):
        super().__init__(detail=detail, status_code=status.HTTP_422_UNPROCESSABLE_ENTITY)