# Deriv Trading Bot - AI-Powered Automated Trading System

A professional, production-grade automated trading bot for the Deriv platform using the official Deriv WebSocket API.

## Features

- **Real-time Market Synchronization**: Live WebSocket connection to Deriv API
- **Advanced Market Analysis**: Technical indicators, price action, market structure
- **AI Prediction Engine**: Machine learning-based market predictions
- **Strict Risk Management**: Capital preservation, position sizing, drawdown limits
- **Automated Trade Execution**: Signal generation and order management
- **Trade Monitoring**: Real-time position tracking and analytics
- **Backtesting Engine**: Historical performance analysis
- **Paper Trading**: Risk-free simulation mode
- **Dashboard**: Real-time system monitoring
- **Comprehensive Logging**: Every action tracked and auditable

## Quick Start

```bash
# Clone repository
git clone https://github.com/momanyijoseph61-alt/deriv-trading-bot.git
cd deriv-trading-bot

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure
cp .env.example .env
nano .env  # Add your Deriv API token

# Run bot
python -m src.main --mode demo
```

## Risk Management Defaults

- **Max Risk per Trade**: 1%
- **Max Daily Loss**: 5%
- **Daily Profit Target**: 10%
- **Max Consecutive Losses**: 3
- **Max Simultaneous Trades**: 2
- **Max Drawdown**: 10%

## Legal Disclaimer

⚠️ **IMPORTANT**: This is for educational purposes. Trading involves risk. Use at your own risk.

## License

MIT License