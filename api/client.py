import requests

from config.urls import BASE_URL


def register_user_request(user_data: dict):
    return requests.post(f"{BASE_URL}/auth/register", json=user_data)


def login_user_request(email: str, password: str):
    payload = {"email": email, "password": password}
    return requests.post(f"{BASE_URL}/auth/login", json=payload)


def get_ingredients_request():
    return requests.get(f"{BASE_URL}/ingredients")