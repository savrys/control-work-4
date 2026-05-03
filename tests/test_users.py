from fastapi.testclient import TestClient
from app.main import app
from app.routers.users import users_db

client = TestClient(app)


class TestUserEndpoints:
    
    def setup_method(self):
        users_db.clear()
    
    def teardown_method(self):
        users_db.clear()
    
    def test_create_user_success(self):
        user_data = {
            "username": "testuser",
            "age": 25,
            "email": "test@example.com",
            "password": "password123",
            "phone": "+1234567890"
        }
        
        response = client.post("/users/", json=user_data)
        assert response.status_code == 201
        
        data = response.json()
        assert data["username"] == user_data["username"]
        assert data["age"] == user_data["age"]
        assert "id" in data
    
    def test_create_user_invalid_age(self):
        user_data = {
            "username": "testuser",
            "age": 15,
            "email": "test@example.com",
            "password": "password123"
        }
        
        response = client.post("/users/", json=user_data)
        assert response.status_code == 422
    
    def test_create_user_invalid_email(self):
        user_data = {
            "username": "testuser",
            "age": 25,
            "email": "invalid-email",
            "password": "password123"
        }
        
        response = client.post("/users/", json=user_data)
        assert response.status_code == 422
    
    def test_create_user_short_password(self):
        user_data = {
            "username": "testuser",
            "age": 25,
            "email": "test@example.com",
            "password": "short"
        }
        
        response = client.post("/users/", json=user_data)
        assert response.status_code == 422
    
    def test_get_existing_user(self):
        user_data = {
            "username": "testuser",
            "age": 25,
            "email": "test@example.com",
            "password": "password123"
        }
        create_response = client.post("/users/", json=user_data)
        user_id = create_response.json()["id"]
        
        response = client.get(f"/users/{user_id}")
        assert response.status_code == 200
        assert response.json()["username"] == user_data["username"]
    
    def test_get_nonexistent_user(self):
        response = client.get("/users/9999")
        assert response.status_code == 404
    
    def test_delete_existing_user(self):
        user_data = {
            "username": "testuser",
            "age": 25,
            "email": "test@example.com",
            "password": "password123"
        }
        create_response = client.post("/users/", json=user_data)
        user_id = create_response.json()["id"]
        
        response = client.delete(f"/users/{user_id}")
        assert response.status_code == 204
        
        get_response = client.get(f"/users/{user_id}")
        assert get_response.status_code == 404
    
    def test_delete_nonexistent_user(self):
        response = client.delete("/users/9999")
        assert response.status_code == 404
    
    def test_duplicate_username(self):
        user_data = {
            "username": "testuser",
            "age": 25,
            "email": "test@example.com",
            "password": "password123"
        }
        
        client.post("/users/", json=user_data)
        response = client.post("/users/", json=user_data)
        assert response.status_code == 409