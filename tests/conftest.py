import pytest

from accounts import store


@pytest.fixture(autouse=True)
def empty_store():
    store.clear()
    yield
    store.clear()
