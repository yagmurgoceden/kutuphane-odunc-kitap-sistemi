import pytest

from app import create_app
from app.db import get_db


@pytest.fixture
def app(tmp_path):
    app = create_app({"DATABASE": str(tmp_path / "test.db"), "TESTING": True})
    yield app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def db(app):
    """Servis fonksiyonlarını doğrudan test etmek için veritabanı bağlantısı."""
    with app.app_context():
        yield get_db()
