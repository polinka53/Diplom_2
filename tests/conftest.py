import uuid
import pytest
import requests

from config.urls import BASE_URL


@pytest.fixture(scope="session")
def base_url():
    """Базовый URL API."""
    return BASE_URL


@pytest.fixture
def generate_user():
    """Генерирует уникальные данные пользователя."""
    def _generate_user():
        uniq = uuid.uuid4().hex[:10]
        return {
            "email": f"test_{uniq}@example.com",
            "password": "password123",
            "name": f"TestUser{uniq}",
        }
    return _generate_user


@pytest.fixture
def register_user(base_url, generate_user):
    """Создаёт пользователя. Возвращает (response, user_data)."""
    def _register_user(user_data=None):
        if user_data is None:
            user_data = generate_user()
        response = requests.post(f"{base_url}/auth/register", json=user_data)
        return response, user_data
    return _register_user


@pytest.fixture
def login_user(base_url, register_user):
    """Логинит пользователя. Возвращает (response, user_data)."""
    def _login_user(user_data=None):
        if user_data is None:
            reg_response, user_data = register_user()
            assert reg_response.status_code == 200
        payload = {
            "email": user_data["email"],
            "password": user_data["password"],
        }
        response = requests.post(f"{base_url}/auth/login", json=payload)
        return response, user_data
    return _login_user


@pytest.fixture
def access_token(login_user):
    """Возвращает accessToken авторизованного пользователя."""
    login_response, _ = login_user()
    assert login_response.status_code == 200
    token = login_response.json().get("accessToken")
    assert token, "Token wasn't returned"
    return token


@pytest.fixture
def auth_headers(access_token):
    return {"Authorization": access_token}


@pytest.fixture
def ingredients_ids(base_url):
    """Возвращает список id ингредиентов."""
    response = requests.get(f"{base_url}/ingredients")
    response.raise_for_status()
    data = response.json().get("data")
    assert data, "Ingredients list is empty"
    return [item["_id"] for item in data]