#!/usr/bin/env python3
"""
Enhanced Automated Crypto Trading Information System v3
Paper-mode educational framework only. No live execution.
"""
import argparse
from dotenv import load_dotenv
import structlog

from data.market_data import fetch_ohlcv_df
from strategies.btc_strategy import generate_signal as btc_signal
from strategies.eth_strategy import generate_signal as eth_signal
from strategies.alt_strategy import generate_signal as alt_signal
from strategies.stable_strategy import generate_signal as stable_signal
from strategies.defi_strategy import generate_signal as defi_signal
from strategies.perp_strategy import generate_signal as perp_signal
from core.risk_manager import RiskManager
from security.audit_logger import log_event
from security.anomaly_detector import detect_anomaly

load_dotenv()
log = structlog.get_logger()

STRATEGY_MAP = {
    "BTC": btc_signal,
    "ETH": eth_signal,
    "ALT": alt_signal,
    "STABLE": stable_signal,
    "DEFI": defi_strategy,
    "PERP": perp_signal,
}

def main():
    parser = argparse.ArgumentParser(description="Crypto Trading Info System v3 (Paper Only)")
    parser.add_argument("--paper", action="store_true", default=True)
    parser.add_argument("--asset", type=str, default="BTC", choices=list(STRATEGY_MAP.keys()))
    parser.add_argument("--symbol", type=str, default="BTC/USDT")
    parser.add_argument("--exchange", type=str, default="binance")
    args = parser.parse_args()

    log.info("system_start", asset=args.asset, symbol=args.symbol, mode="paper")
    log_event("system_start", {"asset": args.asset, "paper": True})

    print("WARNING: Educational software only. Not financial advice. Paper mode only.")
    print(f"Asset class: {args.asset} | Symbol: {args.symbol}\n")

    try:
        df = fetch_ohlcv_df(args.exchange, args.symbol, timeframe="1h", limit=300)
        if df is None or df.empty:
            print("No market data retrieved.")
            return

        # Feature engineering (enhanced)
        close = df["close"]
        latest = {
            "close": float(close.iloc[-1]),
            "ma50": float(close.rolling(50).mean().iloc[-1]) if len(df) >= 50 else float(close.iloc[-1]),
            "ma200": float(close.rolling(200).mean().iloc[-1]) if len(df) >= 200 else float(close.mean()),
            "rsi": float(100 - (100 / (1 + (close.diff().clip(lower=0).rolling(14).mean() / (-close.diff().clip(upper=0).rolling(14).mean()))))).iloc[-1] if len(df) > 14 else 50.0,
            "atr_pct": float((df["high"] - df["low"]).rolling(14).mean().iloc[-1] / close.iloc[-1] * 100) if len(df) > 14 else 2.0,
            "volatility": float(close.pct_change().std() * 100) if len(df) > 1 else 1.0,
            "volume_ratio": float(df["volume"].iloc[-1] / df["volume"].rolling(20).mean().iloc[-1]) if len(df) > 20 else 1.0,
        }

        # Anomaly check
        anomaly = detect_anomaly(latest)
        if anomaly:
            log_event("anomaly_detected", {"details": anomaly, "asset": args.asset})
            print(f"Anomaly detected: {anomaly} — holding for safety.")
            return

        signal_fn = STRATEGY_MAP.get(args.asset.upper(), btc_signal)
        signal = signal_fn(latest)

        risk_mgr = RiskManager()
        capital = 10000.0
        size = 0.0
        if signal in ("LONG", "SHORT") and risk_mgr.check_order(args.symbol, capital * 0.03, capital, 0.0):
            size = risk_mgr.suggested_size(capital, latest["atr_pct"], signal)

        log_event("signal_generated", {"signal": signal, "size": size, "asset": args.asset, "features": {k: round(v, 4) for k, v in latest.items()}})
        print(f"Signal: {signal}")
        print(f"Suggested paper size (risk-adjusted): {size:.2f} of {capital} paper capital")
        print("Risk gates, anomaly detector, and audit logging active.")

    except Exception as e:
        log.error("runtime_error", error=str(e))
        print(f"Error (safe fallback): {e}")

if __name__ == "__main__":
    main()
