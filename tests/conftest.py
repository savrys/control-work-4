import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.routers.users import users_db


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture(autouse=True)
def clean_users_db():
    users_db.clear()
    yield
    users_db.clear()


@pytest.fixture
def app_instance():
    return app


@pytest.fixture
async def async_client():
    from httpx import AsyncClient, ASGITransport
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        yield client