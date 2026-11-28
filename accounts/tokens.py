"""Password-reset tokens: creation and expiry checks."""

import secrets
from dataclasses import dataclass

DEFAULT_TTL_MINUTES = 15


@dataclass(frozen=True)
class ResetToken:
    value: str
    user_id: int
    issued_at: float  # seconds since the epoch
    ttl_minutes: int = DEFAULT_TTL_MINUTES


def issue_token(user_id: int, now: float, ttl_minutes: int = DEFAULT_TTL_MINUTES) -> ResetToken:
    """Create a single-use reset token for a user."""
    return ResetToken(secrets.token_urlsafe(16), user_id, now, ttl_minutes)


def expires_at(token: ResetToken) -> float:
    """The moment (seconds since the epoch) the token stops being valid."""
    return token.issued_at + token.ttl_minutes * 60 * 60


def is_valid(token: ResetToken, now: float) -> bool:
    return now < expires_at(token)
