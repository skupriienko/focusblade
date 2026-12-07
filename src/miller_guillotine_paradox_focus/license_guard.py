"""MIT Open-Source license verification helper for miller-guillotine-paradox-focus."""
from __future__ import annotations

from typing import Any


def verify_license_token(token: str | None = None) -> dict[str, Any]:
    """Return OSS MIT license status (no commercial enforcement)."""
    return {
        "valid": True,
        "tier": "oss_mit",
        "enforced": False,
        "token_provided": bool(token and token.strip()),
        "reason": "Permissive MIT Open-Source License",
    }
