"""The password-reset flow: request a link, then use it to set a new password."""

import hashlib

from accounts import store
from accounts.tokens import issue_token, is_valid

MIN_PASSWORD_LENGTH = 8


class ResetError(Exception):
    """Raised when a reset can't be completed. The message is shown to the user."""


def request_reset(user_id: int, now: float) -> str:
    """Issue a reset token and return the value that goes into the emailed link."""
    token = issue_token(user_id, now)
    store.save(token)
    return token.value


def reset_password(token_value: str, new_password: str, now: float, users: dict) -> None:
    token = store.find(token_value)
    if token is None:
        raise ResetError("This reset link is not valid.")
    if not is_valid(token, now):
        raise ResetError("This reset link has expired. Request a new one.")
    if len(new_password) < MIN_PASSWORD_LENGTH:
        raise ResetError(f"Passwords need at least {MIN_PASSWORD_LENGTH} characters.")

    # Demo only: real services use a slow, salted hash such as bcrypt or argon2.
    users[token.user_id]["password_hash"] = hashlib.sha256(new_password.encode()).hexdigest()
    store.revoke(token_value)  # links are single-use
