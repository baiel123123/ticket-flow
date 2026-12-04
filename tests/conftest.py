import pytest
from httpx import ASGITransport, AsyncClient
from testcontainers.postgres import PostgresContainer

from app.main import app


@pytest.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client



@pytest.fixture(scope="module")
def postgres_container():
    """Start PostgreSQL container for the test module."""
    with PostgresContainer("postgres:16", driver=None) as postgres:
        yield postgres
