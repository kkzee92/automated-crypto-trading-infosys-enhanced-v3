"""Stablecoin Strategy: Depeg / yield monitoring focus (educational)."""
from typing import Dict

def generate_signal(data: Dict) -> str:
    # Stables should rarely signal directional; mostly HOLD or alert
    price = data.get("close", 1.0)
    if abs(price - 1.0) > 0.01:  # crude depeg proxy
        return "ALERT_DEPEG"
    return "HOLD"
