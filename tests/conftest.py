import pytest

from config.urls import BASE_URL
from helpers.user_helpers import generate_user_data
from api.client import (
    register_user_request,
    login_user_request,
    get_ingredients_request,
)


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture
def generate_user():
    def _generate_user():
        return generate_user_data()

    return _generate_user


@pytest.fixture
def register_user(generate_user):
    def _register_user(user_data=None):
        if user_data is None:
            user_data = generate_user()
        response = register_user_request(user_data)
        return response, user_data

    return _register_user


@pytest.fixture
def login_user(register_user):
    def _login_user(user_data=None):
        if user_data is None:
            register_response, user_data = register_user()
            assert register_response.status_code == 200

        response = login_user_request(
            email=user_data["email"],
            password=user_data["password"],
        )
        return response, user_data

    return _login_user


@pytest.fixture
def access_token(login_user):
    login_response, _ = login_user()
    assert login_response.status_code == 200
    token = login_response.json().get("accessToken")
    assert token, "accessToken не вернулся в ответе"
    return token


@pytest.fixture
def auth_headers(access_token):
    return {"Authorization": access_token}


@pytest.fixture
def ingredients_ids():
    response = get_ingredients_request()
    response.raise_for_status()
    data = response.json().get("data")
    assert data, "Список ингредиентов пуст или отсутствует"
    return [item["_id"] for item in data]