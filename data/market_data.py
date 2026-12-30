"""Market data collector — public OHLCV via CCXT (paper/educational)."""
import ccxt
import pandas as pd
from typing import Optional

def fetch_ohlcv_df(exchange_id: str, symbol: str, timeframe: str = "1h", limit: int = 200) -> Optional[pd.DataFrame]:
    try:
        exchange_class = getattr(ccxt, exchange_id)
        exchange = exchange_class({"enableRateLimit": True})
        ohlcv = exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
        df = pd.DataFrame(ohlcv, columns=["timestamp", "open", "high", "low", "close", "volume"])
        df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
        return df
    except Exception as e:
        print(f"Data fetch error: {e}")
        return None
