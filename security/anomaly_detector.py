"""Simple anomaly detector for price/volume/volatility spikes."""
from typing import Optional, Dict

def detect_anomaly(features: Dict) -> Optional[str]:
    vol = features.get("volatility", 0)
    atr = features.get("atr_pct", 0)
    vol_ratio = features.get("volume_ratio", 1.0)
    rsi = features.get("rsi", 50)

    if vol > 12.0 or atr > 8.0:
        return "extreme_volatility"
    if vol_ratio > 5.0:
        return "volume_spike"
    if rsi > 85 or rsi < 15:
        return "extreme_rsi"
    return None
