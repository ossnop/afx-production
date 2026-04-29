"""AFX runtime clock utilities."""

from __future__ import annotations

from datetime import datetime, timezone


def now_utc() -> str:
    """Return current UTC timestamp as ISO string."""
    return datetime.now(timezone.utc).isoformat()


def now_epoch_ms() -> int:
    """Return current UTC epoch in milliseconds."""
    return int(datetime.now(timezone.utc).timestamp() * 1000)
