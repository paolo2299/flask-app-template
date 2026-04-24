"""Shared test fixtures."""

import pytest

from app import create_app


def _test_config(tmp_path, **overrides):
    config = {
        "TESTING": True,
        "SECRET_KEY": "test-secret-key",
        "DATABASE_PATH": str(tmp_path / "test.db"),
    }
    config.update(overrides)
    return config


@pytest.fixture
def app(tmp_path):
    """Create a Flask app for testing with an isolated SQLite DB."""
    return create_app(_test_config(tmp_path))


@pytest.fixture
def client(app):
    """Flask test client."""
    return app.test_client()
