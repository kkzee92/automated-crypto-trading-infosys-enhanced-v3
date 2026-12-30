# Cyber & Data Security Architecture — v3

## Threat Model
- Compromised API keys or credentials
- Host / container compromise
- Supply-chain / dependency risks
- Misconfiguration
- Data leakage of strategy logic or positions
- Malicious or manipulated market data feeds
- Insider or process risks

## Layered Defense (Zero-Trust)
1. **Least Privilege**
   - Read-only or trade-only keys only
   - No withdrawal, no unnecessary futures/margin permissions
   - Separate keys per function where practical

2. **Secrets Management**
   - Environment variables or dedicated secrets manager only
   - Never hardcode, never commit, never log
   - Rotation policy

3. **Network & Host**
   - IP allow-lists on any keys
   - Minimal host, non-root, regular updates
   - Firewall restricting outbound

4. **Audit & Monitoring**
   - Structured logging of all signals, risk decisions, anomalies
   - Independent kill switch
   - Anomaly detection on volatility, volume, sizing

5. **Data Integrity**
   - Validate market data ranges
   - Prefer multiple data sources for critical signals
   - Encrypt any persistent local state

6. **Process Isolation**
   - Risk gate is separate and authoritative
   - Strategies cannot bypass risk checks
   - Paper mode enforced by default

## Implementation
- `security/audit_logger.py`: Safe structured events
- `security/anomaly_detector.py`: Volatility / volume / RSI extremes
- `core/risk_manager.py`: Deterministic veto and sizing
- All secrets loaded exclusively from environment

**Never enable withdrawal on automated keys. Prefer paper trading.**
