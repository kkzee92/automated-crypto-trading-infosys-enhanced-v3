"""Perpetual Futures Strategy: Funding + momentum awareness (educational)."""
from typing import Dict

def generate_signal(data: Dict) -> str:
    price = data.get("close", 0)
    ma50 = data.get("ma50", 0)
    atr = data.get("atr_pct", 2.0)
    # Funding rate would be fetched separately in full system
    if price > ma50 and atr < 4.0:
        return "LONG"
    elif price < ma50:
        return "SHORT"
    return "HOLD"
