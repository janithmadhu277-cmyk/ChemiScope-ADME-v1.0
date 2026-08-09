from __future__ import annotations

import math
from typing import Any


def safe_round(value: Any, digits: int = 3) -> Any:
    if isinstance(value, (int, str, bool)) or value is None:
        return value
    try:
        x = float(value)
        if math.isnan(x) or math.isinf(x):
            return value
        return round(x, digits)
    except (TypeError, ValueError):
        return value


def status_icon(status: str) -> str:
    status = status.upper()
    if status == "PASS":
        return "✓ PASS"
    if status in {"WARNING", "BORDERLINE"}:
        return "⚠ WARNING"
    if status == "FAIL":
        return "✕ FAIL"
    return status
