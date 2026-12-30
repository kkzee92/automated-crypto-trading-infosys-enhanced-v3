# Security Policy

This is an educational/research framework for paper trading information systems.

## Reporting
If you discover a security issue in the architecture or code examples, please open a private issue or contact the repository owner. Do not disclose publicly until addressed.

## Key Rules
- Never commit secrets, API keys, or private keys.
- Prefer paper mode indefinitely.
- If connecting to any exchange for data, use read-only keys with IP restrictions.
- Never enable withdrawal permissions on any automated key.
- Review all dependencies before use.

See `docs/security-architecture.md` for the full architecture.
