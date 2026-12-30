"""ETH Strategy: Relative strength vs BTC proxy + momentum (educational)."""
from typing import Dict

def generate_signal(data: Dict) -> str:
    price = data.get("close", 0)
    ma50 = data.get("ma50", 0)
    rsi = data.get("rsi", 50)
    # In full system, compare to BTC relative performance
    if price > ma50 and 45 < rsi < 75:
        return "LONG"
    elif price < ma50 and rsi < 40:
        return "SHORT"
    return "HOLD"
