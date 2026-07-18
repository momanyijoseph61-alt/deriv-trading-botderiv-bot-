"""Configuration management for Deriv Trading Bot."""
import os
from dataclasses import dataclass, field
from typing import List, Optional
from dotenv import load_dotenv
import logging

load_dotenv()


@dataclass
class RiskConfig:
    """Risk management configuration."""
    max_risk_per_trade: float = 0.01  # 1%
    max_daily_loss: float = 0.05  # 5%
    daily_profit_target: float = 0.10  # 10%
    max_consecutive_losses: int = 3
    max_simultaneous_trades: int = 2
    max_drawdown: float = 0.10  # 10%
    min_balance: float = 100.0


@dataclass
class IndicatorConfig:
    """Technical indicator configuration."""
    # Trend
    ema_short: int = 20
    ema_mid: int = 50
    ema_long: int = 100
    ema_trend: int = 200
    
    # Momentum
    rsi_period: int = 14
    rsi_overbought: int = 70
    rsi_oversold: int = 30
    macd_fast: int = 12
    macd_slow: int = 26
    macd_signal: int = 9
    
    # Volatility
    atr_period: int = 14
    bb_period: int = 20
    bb_std_dev: float = 2.0


@dataclass
class TradingConfig:
    """Trading strategy configuration."""
    symbols: List[str] = field(default_factory=lambda: ["EURUSD", "GBPUSD"])
    timeframes: List[str] = field(default_factory=lambda: ["1m", "5m", "15m", "30m", "1h"])
    min_confidence: float = 0.65
    demo_mode: bool = True
    account_currency: str = "USD"
    initial_balance: float = 1000.0


@dataclass
class APIConfig:
    """Deriv API configuration."""
    api_token: str = ""
    api_endpoint: str = "wss://ws.derivws.com/websockets/v3"
    request_timeout: int = 30
    enable_ssl_verification: bool = True


@dataclass
class DatabaseConfig:
    """Database configuration."""
    url: str = "sqlite:///trading_bot.db"
    echo: bool = False
    pool_size: int = 20
    max_overflow: int = 0


@dataclass
class DashboardConfig:
    """Dashboard configuration."""
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = False
    reload: bool = False


@dataclass
class NotificationConfig:
    """Notification configuration."""
    email_enabled: bool = False
    slack_enabled: bool = False
    telegram_enabled: bool = False
    email_sender: Optional[str] = None
    email_password: Optional[str] = None
    slack_webhook: Optional[str] = None
    telegram_token: Optional[str] = None
    telegram_chat_id: Optional[str] = None


class Config:
    """Main configuration class."""
    
    def __init__(self):
        self.risk = RiskConfig(
            max_risk_per_trade=float(os.getenv("MAX_RISK_PER_TRADE", 0.01)),
            max_daily_loss=float(os.getenv("MAX_DAILY_LOSS", 0.05)),
            daily_profit_target=float(os.getenv("DAILY_PROFIT_TARGET", 0.10)),
            max_consecutive_losses=int(os.getenv("MAX_CONSECUTIVE_LOSSES", 3)),
            max_simultaneous_trades=int(os.getenv("MAX_SIMULTANEOUS_TRADES", 2)),
            max_drawdown=float(os.getenv("MAX_DRAWDOWN", 0.10)),
            min_balance=float(os.getenv("MIN_BALANCE", 100)),
        )
        
        self.indicators = IndicatorConfig(
            ema_short=int(os.getenv("EMA_SHORT", 20)),
            ema_mid=int(os.getenv("EMA_MID", 50)),
            ema_long=int(os.getenv("EMA_LONG", 100)),
            ema_trend=int(os.getenv("EMA_TREND", 200)),
            rsi_period=int(os.getenv("RSI_PERIOD", 14)),
            rsi_overbought=int(os.getenv("RSI_OVERBOUGHT", 70)),
            rsi_oversold=int(os.getenv("RSI_OVERSOLD", 30)),
            macd_fast=int(os.getenv("MACD_FAST", 12)),
            macd_slow=int(os.getenv("MACD_SLOW", 26)),
            macd_signal=int(os.getenv("MACD_SIGNAL", 9)),
            atr_period=int(os.getenv("ATR_PERIOD", 14)),
            bb_period=int(os.getenv("BB_PERIOD", 20)),
            bb_std_dev=float(os.getenv("BB_STD_DEV", 2.0)),
        )
        
        symbols = os.getenv("TRADING_SYMBOLS", "EURUSD,GBPUSD")
        timeframes = os.getenv("TIMEFRAMES", "1m,5m,15m,30m,1h")
        
        self.trading = TradingConfig(
            symbols=[s.strip() for s in symbols.split(",")],
            timeframes=[t.strip() for t in timeframes.split(",")],
            min_confidence=float(os.getenv("MIN_CONFIDENCE", 0.65)),
            demo_mode=os.getenv("DEMO_MODE", "true").lower() == "true",
            account_currency=os.getenv("ACCOUNT_CURRENCY", "USD"),
            initial_balance=float(os.getenv("INITIAL_BALANCE", 1000)),
        )
        
        self.api = APIConfig(
            api_token=os.getenv("DERIV_API_TOKEN", ""),
            api_endpoint=os.getenv("DERIV_API_ENDPOINT", "wss://ws.derivws.com/websockets/v3"),
            request_timeout=int(os.getenv("REQUEST_TIMEOUT", 30)),
            enable_ssl_verification=os.getenv("ENABLE_SSL_VERIFICATION", "true").lower() == "true",
        )
        
        self.database = DatabaseConfig(
            url=os.getenv("DATABASE_URL", "sqlite:///trading_bot.db"),
            echo=os.getenv("DATABASE_ECHO", "false").lower() == "true",
            pool_size=int(os.getenv("DATABASE_POOL_SIZE", 20)),
            max_overflow=int(os.getenv("DATABASE_MAX_OVERFLOW", 0)),
        )
        
        self.dashboard = DashboardConfig(
            host=os.getenv("DASHBOARD_HOST", "0.0.0.0"),
            port=int(os.getenv("DASHBOARD_PORT", 8000)),
            debug=os.getenv("DASHBOARD_DEBUG", "false").lower() == "true",
        )
        
        self.notifications = NotificationConfig(
            email_enabled=os.getenv("ENABLE_EMAIL_NOTIFICATIONS", "false").lower() == "true",
            slack_enabled=os.getenv("ENABLE_SLACK_NOTIFICATIONS", "false").lower() == "true",
            telegram_enabled=os.getenv("ENABLE_TELEGRAM_NOTIFICATIONS", "false").lower() == "true",
            email_sender=os.getenv("EMAIL_SENDER"),
            email_password=os.getenv("EMAIL_PASSWORD"),
            slack_webhook=os.getenv("SLACK_WEBHOOK_URL"),
            telegram_token=os.getenv("TELEGRAM_BOT_TOKEN"),
            telegram_chat_id=os.getenv("TELEGRAM_CHAT_ID"),
        )
        
        self.log_level = os.getenv("LOG_LEVEL", "INFO")
        self.log_dir = os.getenv("LOG_DIR", "logs")
        
    @classmethod
    def from_env(cls) -> "Config":
        """Load configuration from environment variables."""
        return cls()
    
    def validate(self) -> bool:
        """Validate configuration."""
        if not self.api.api_token:
            logging.warning("Deriv API token not configured")
            return False
        if self.risk.max_risk_per_trade <= 0 or self.risk.max_risk_per_trade > 0.1:
            logging.error("Invalid max_risk_per_trade")
            return False
        if len(self.trading.symbols) == 0:
            logging.error("No trading symbols configured")
            return False
        return True
