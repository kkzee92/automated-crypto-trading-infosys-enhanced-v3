"""Deterministic risk gate and sizing. Strategy-agnostic veto power."""
from typing import Optional

class RiskManager:
    def __init__(self, max_position_pct: float = 0.05, max_drawdown_pct: float = 0.15):
        self.max_position_pct = max_position_pct
        self.max_drawdown_pct = max_drawdown_pct
        self.kill_switch = False

    def check_order(self, symbol: str, proposed_notional: float, capital: float, current_exposure: float) -> bool:
        if self.kill_switch:
            return False
        if proposed_notional > capital * self.max_position_pct:
            return False
        if current_exposure + proposed_notional > capital * 0.3:  # total exposure cap
            return False
        return True

    def suggested_size(self, capital: float, atr_pct: float, signal: str) -> float:
        if signal not in ("LONG", "SHORT"):
            return 0.0
        # Volatility-adjusted: smaller size when ATR is high
        vol_factor = max(atr_pct, 0.5)
        base = capital * 0.03
        return min(base / vol_factor, capital * self.max_position_pct)

    def activate_kill_switch(self):
        self.kill_switch = True
