"""Initialize errors module."""
from src.errors.exceptions import (
    BotException,
    ConfigError,
    ConnectionError,
    AuthenticationError,
    APIError,
    RiskViolation,
    InsufficientBalance,
    TradeExecutionError,
    DatabaseError,
    ValidationError,
)

__all__ = [
    "BotException",
    "ConfigError",
    "ConnectionError",
    "AuthenticationError",
    "APIError",
    "RiskViolation",
    "InsufficientBalance",
    "TradeExecutionError",
    "DatabaseError",
    "ValidationError",
]
