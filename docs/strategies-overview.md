# Asset-Class Specific Strategy Outlines

Educational sketches only. Rigorous backtesting required before any use.

## BTC
- Dual moving average (50/200) trend filter
- RSI confirmation (avoid extremes)
- ATR / volatility filter for sizing and entry
- High liquidity, suitable as portfolio core

## ETH
- Momentum relative to broader market / BTC
- Similar trend filters with correlation awareness

## Altcoins
- Momentum + volume surge confirmation
- Stricter position size caps due to higher volatility and lower liquidity
- Mean-reversion components in ranging conditions

## Stablecoins
- Primarily monitoring for depeg risk and yield opportunities
- Capital preservation focus; directional signals rare

## DeFi
- Yield / TVL / protocol health proxies
- Smart-contract and impermanent-loss awareness
- On-chain data preferred

## Perpetuals
- Funding rate awareness + basis
- Stronger liquidation and funding risk controls
- Isolated from spot strategies

All strategies feed into the shared risk gate. No strategy may execute independently.
