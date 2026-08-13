import re
from typing import List
from app.core.exceptions import ValidationError


class SymbolValidator:
    @staticmethod
    def validate_symbol(symbol: str) -> str:
        if not symbol or not isinstance(symbol, str):
            raise ValidationError("Symbol must be a non-empty string")

        if not re.match(r"^[A-Z0-9]+$", symbol.upper()):
            raise ValidationError("Symbol must contain only alphanumeric characters")

        return symbol.upper()

    @staticmethod
    def validate_symbols(symbols: List[str]) -> List[str]:
        if not symbols:
            raise ValidationError("Symbols list cannot be empty")

        if len(symbols) > 100:
            raise ValidationError("Too many symbols (max 100)")

        return [SymbolValidator.validate_symbol(s) for s in symbols]


class IntervalValidator:
    VALID_INTERVALS = {
        "1m", "3m", "5m", "15m", "30m",
        "1h", "2h", "4h", "6h", "8h", "12h",
        "1d", "3d", "1w", "1M"
    }

    @staticmethod
    def validate_interval(interval: str) -> str:
        if interval not in IntervalValidator.VALID_INTERVALS:
            raise ValidationError(
                f"Invalid interval. Must be one of: {', '.join(IntervalValidator.VALID_INTERVALS)}"
            )
        return interval