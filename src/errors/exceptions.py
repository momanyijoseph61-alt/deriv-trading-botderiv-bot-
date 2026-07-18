"""Custom exceptions for Deriv Trading Bot."""


class BotException(Exception):
    """Base exception for bot."""
    pass


class ConfigError(BotException):
    """Configuration error."""
    pass


class ConnectionError(BotException):
    """Connection error."""
    pass


class AuthenticationError(BotException):
    """Authentication error."""
    pass


class APIError(BotException):
    """API error."""
    pass


class RiskViolation(BotException):
    """Risk management violation."""
    pass


class InsufficientBalance(BotException):
    """Insufficient account balance."""
    pass


class TradeExecutionError(BotException):
    """Trade execution error."""
    pass


class DatabaseError(BotException):
    """Database error."""
    pass


class ValidationError(BotException):
    """Validation error."""
    pass
