"""Structured audit logger. Never logs secrets."""
import structlog
from datetime import datetime
from typing import Any, Dict

log = structlog.get_logger()

def log_event(event_type: str, details: Dict[str, Any]) -> None:
    # Strip any potential sensitive keys
    safe = {k: v for k, v in details.items() if "key" not in k.lower() and "secret" not in k.lower() and "password" not in k.lower()}
    log.info(
        "audit_event",
        event=event_type,
        timestamp=datetime.utcnow().isoformat() + "Z",
        **safe,
    )
