# app/config.py
APP_TITLE = "Portfolio Analyzer v2"
APP_ICON = "📈"
VERSION = "2.0"

DEFAULT_CURRENCY = "EUR"
RISK_FREE_RATE = 0.02  # 2% - da sostituire con ECB dinamico in futuro

# Path
DB_PATH = "data/portfolio.db"
CACHE_DIR = "data/cache"

# Cache durations (giorni)
PRICE_CACHE_DAYS = 1
HISTORY_CACHE_DAYS = 30