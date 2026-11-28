"""In-memory token store (a real service would use a database)."""

from accounts.tokens import ResetToken

_tokens: dict[str, ResetToken] = {}


def save(token: ResetToken) -> None:
    _tokens[token.value] = token


def find(value: str) -> ResetToken | None:
    return _tokens.get(value)


def revoke(value: str) -> None:
    _tokens.pop(value, None)


def clear() -> None:
    _tokens.clear()
