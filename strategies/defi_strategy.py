"""DeFi Strategy: Yield / TVL proxy signals (educational placeholder)."""
from typing import Dict

def generate_signal(data: Dict) -> str:
    # In production: pull TVL, APY from DefiLlama etc.
    rsi = data.get("rsi", 50)
    if rsi < 30:
        return "LONG"  # mean-reversion bias for tokens
    return "HOLD"
