# Automated Cryptocurrency Trading Information System — Enhanced v3

**Educational & Research Framework Only** — Not financial advice. No live order execution. Paper trading / simulation only. Cryptocurrency trading involves substantial risk of loss.

This repository is an enhanced modular architecture for **automated cryptocurrency trading information systems**. It emphasizes:

- Multi-factor adaptive signal generation tailored per asset class
- Zero-trust cyber and data security architecture
- Deterministic risk gates and kill switches
- Anomaly detection and auditability
- Clean separation of data, signals, risk, and (paper) execution

## Architecture Overview

```
Data Collectors → Feature Engineering → Asset-Class Strategies → Anomaly Detector → Risk Gate → Paper Signal / Log
                          ↑
                     Security Layer (secrets, audit, zero-trust checks)
```

### Core Principles
1. Signals never directly touch capital or exchanges for execution.
2. Risk gate is mandatory, deterministic, and can veto any signal.
3. Least-privilege: API keys (if ever used) are read-only or trade-only with no withdrawal.
4. Full audit trail of every decision.
5. Multiple independent kill switches.
6. Zero-trust for feeds, secrets, and strategy outputs.
7. Asset-class specific strategy modules.

## Asset Class Strategies (Enhanced)

| Asset Class       | Primary Approaches                          | Key Controls                  |
|-------------------|---------------------------------------------|-------------------------------|
| BTC               | Dual-MA + RSI + ATR trend/momentum          | Low leverage, high liquidity  |
| ETH               | Relative strength vs BTC + momentum         | Correlation filter            |
| Altcoins          | Momentum + volume surge + mean-reversion    | Strict size caps, higher vol  |
| Stablecoins       | Yield/arbitrage monitoring, depeg alerts    | Capital preservation          |
| DeFi              | TVL / yield + smart-contract risk proxy     | On-chain monitoring emphasis  |
| Perpetuals        | Funding rate + basis + momentum             | Liquidation & funding risk    |

Detailed outlines and indicator notes are in `docs/`.

## Security & Data Architecture

See `docs/security-architecture.md` and `security/` for:
- Threat model and layered defenses
- Secrets management (env-only, never logged)
- Audit logging
- Anomaly detection
- Zero-trust validation of signals and data
- Kill switches

## Quick Start (Paper Mode)

```bash
git clone https://github.com/kkzee92/automated-crypto-trading-infosys-enhanced-v3.git
cd automated-crypto-trading-infosys-enhanced-v3
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
cp .env.example .env  # fill only if needed for public data feeds
python main.py --asset BTC --symbol BTC/USDT --paper
```

**Disclaimer**: Educational project only. Not investment advice. Past performance is not indicative of future results. Always conduct your own research. This system does not place live orders.

## License
MIT
