"""Altcoin Strategy: Momentum + volume confirmation, stricter filters (educational)."""
from typing import Dict

def generate_signal(data: Dict) -> str:
    price = data.get("close", 0)
    ma50 = data.get("ma50", 0)
    vol_ratio = data.get("volume_ratio", 1.0)
    rsi = data.get("rsi", 50)
    if price > ma50 and vol_ratio > 1.5 and 50 < rsi < 75:
        return "LONG"
    elif price < ma50 and rsi < 35:
        return "SHORT"
    return "HOLD"
