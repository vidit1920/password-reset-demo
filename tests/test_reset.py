import pytest

from accounts.reset import ResetError, request_reset, reset_password

MINUTE = 60


def make_users():
    return {1: {"email": "ana@example.com", "password_hash": "old"}}


def test_reset_within_lifetime_changes_password():
    users = make_users()
    link = request_reset(user_id=1, now=0)
    reset_password(link, "correct horse battery", now=5 * MINUTE, users=users)
    assert users[1]["password_hash"] != "old"


def test_link_from_30_minutes_ago_is_rejected():
    users = make_users()
    link = request_reset(user_id=1, now=0)
    with pytest.raises(ResetError, match="expired"):
        reset_password(link, "correct horse battery", now=30 * MINUTE, users=users)
    assert users[1]["password_hash"] == "old"


def test_short_password_is_rejected():
    link = request_reset(user_id=1, now=0)
    with pytest.raises(ResetError, match="at least"):
        reset_password(link, "short", now=MINUTE, users=make_users())


def test_link_works_only_once():
    users = make_users()
    link = request_reset(user_id=1, now=0)
    reset_password(link, "correct horse battery", now=MINUTE, users=users)
    with pytest.raises(ResetError, match="not valid"):
        reset_password(link, "another good password", now=2 * MINUTE, users=users)
