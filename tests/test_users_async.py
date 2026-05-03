import pytest
from httpx import AsyncClient, ASGITransport
from faker import Faker
from app.main import app
from app.routers.users import users_db

fake = Faker()


class TestUserEndpointsAsync:
    
    @pytest.fixture(autouse=True)
    def clean_db(self):
        users_db.clear()
        yield
        users_db.clear()
    
    @pytest.fixture
    async def async_client(self):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            yield client
    
    @pytest.mark.asyncio
    async def test_create_user_success(self, async_client):
        user_data = {
            "username": fake.user_name(),
            "age": fake.random_int(min=19, max=100),
            "email": fake.email(),
            "password": fake.password(length=10),
            "phone": fake.phone_number()
        }
        
        response = await async_client.post("/users/", json=user_data)
        assert response.status_code == 201
        
        data = response.json()
        assert data["username"] == user_data["username"]
        assert data["age"] == user_data["age"]
        assert "id" in data
    
    @pytest.mark.asyncio
    async def test_get_existing_user(self, async_client):
        user_data = {
            "username": fake.user_name(),
            "age": 25,
            "email": fake.email(),
            "password": "password123"
        }
        create_response = await async_client.post("/users/", json=user_data)
        user_id = create_response.json()["id"]
        
        response = await async_client.get(f"/users/{user_id}")
        assert response.status_code == 200
        assert response.json()["username"] == user_data["username"]
    
    @pytest.mark.asyncio
    async def test_get_nonexistent_user(self, async_client):
        response = await async_client.get("/users/9999")
        assert response.status_code == 404
    
    @pytest.mark.asyncio
    async def test_delete_existing_user(self, async_client):
        user_data = {
            "username": fake.user_name(),
            "age": 30,
            "email": fake.email(),
            "password": "password123"
        }
        create_response = await async_client.post("/users/", json=user_data)
        user_id = create_response.json()["id"]
        
        response = await async_client.delete(f"/users/{user_id}")
        assert response.status_code == 204
        
        get_response = await async_client.get(f"/users/{user_id}")
        assert get_response.status_code == 404
    
    @pytest.mark.asyncio
    async def test_double_delete(self, async_client):
        user_data = {
            "username": fake.user_name(),
            "age": 25,
            "email": fake.email(),
            "password": "password123"
        }
        create_response = await async_client.post("/users/", json=user_data)
        user_id = create_response.json()["id"]
        
        await async_client.delete(f"/users/{user_id}")
        response = await async_client.delete(f"/users/{user_id}")
        assert response.status_code == 404
    
    @pytest.mark.asyncio
    async def test_invalid_age(self, async_client):
        user_data = {
            "username": fake.user_name(),
            "age": 15,
            "email": fake.email(),
            "password": fake.password(length=10)
        }
        
        response = await async_client.post("/users/", json=user_data)
        assert response.status_code == 422
    
    @pytest.mark.asyncio
    async def test_boundary_values(self, async_client):
        user_data = {
            "username": fake.user_name(),
            "age": 19,
            "email": fake.email(),
            "password": "12345678"
        }
        
        response = await async_client.post("/users/", json=user_data)
        assert response.status_code == 201