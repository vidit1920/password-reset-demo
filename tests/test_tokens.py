from accounts.tokens import expires_at, issue_token, is_valid

MINUTE = 60


def test_fresh_token_is_valid():
    token = issue_token(user_id=1, now=0)
    assert is_valid(token, now=10 * MINUTE)


def test_token_expires_after_its_lifetime():
    token = issue_token(user_id=1, now=0, ttl_minutes=15)
    assert not is_valid(token, now=16 * MINUTE)


def test_expiry_time():
    token = issue_token(user_id=1, now=1_000, ttl_minutes=15)
    assert expires_at(token) == 1_000 + 15 * MINUTE
