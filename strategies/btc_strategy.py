"""BTC Strategy: Dual-MA trend + RSI confirmation + ATR filter (educational)."""
from typing import Dict

def generate_signal(data: Dict) -> str:
    price = data.get("close", 0)
    ma50 = data.get("ma50", 0)
    ma200 = data.get("ma200", 0)
    rsi = data.get("rsi", 50)
    atr = data.get("atr_pct", 2.0)

    if price <= 0 or ma50 <= 0:
        return "HOLD"

    # Trend + momentum + not extreme volatility
    if price > ma50 > ma200 and 40 < rsi < 70 and atr < 5.0:
        return "LONG"
    elif price < ma50 < ma200 and 30 < rsi < 60:
        return "SHORT"
    return "HOLD"
