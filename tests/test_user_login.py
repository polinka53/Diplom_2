import allure
import requests


@allure.feature("Логин пользователя")
class TestUserLogin:

    @allure.title("Успешный вход под существующим пользователем")
    def test_login_existing_user_success(self, base_url, register_user):
        with allure.step("Регистрируем нового пользователя"):
            register_response, user = register_user()
            assert register_response.status_code == 200

        payload = {"email": user["email"], "password": user["password"]}

        with allure.step("Отправляем запрос на логин"):
            response = requests.post(f"{base_url}/auth/login", json=payload)

        with allure.step("Проверяем успешный вход и наличие токенов"):
            assert response.status_code == 200
            body = response.json()
            assert body["success"] is True
            assert "accessToken" in body
            assert "refreshToken" in body
            assert body["user"]["email"] == user["email"]

    @allure.title("Вход с неверным логином или паролем невозможен")
    def test_login_with_wrong_credentials(self, base_url, register_user):
        with allure.step("Регистрируем пользователя"):
            register_response, user = register_user()
            assert register_response.status_code == 200

        wrong_payload = {"email": user["email"], "password": "wrong_password"}

        with allure.step("Пробуем залогиниться с неверным паролем"):
            response = requests.post(f"{base_url}/auth/login", json=wrong_payload)

        with allure.step("Проверяем код 401 и сообщение 'email or password are incorrect'"):
            assert response.status_code == 401
            body = response.json()
            assert body["success"] is False
            assert body["message"] == "email or password are incorrect"