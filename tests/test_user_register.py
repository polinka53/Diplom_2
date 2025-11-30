import allure
import requests


@allure.feature("Регистрация пользователя")
class TestUserRegister:

    @allure.title("Можно создать уникального пользователя")
    def test_create_unique_user_success(self, base_url, generate_user):
        user = generate_user()

        with allure.step("Отправляем запрос на регистрацию нового пользователя"):
            response = requests.post(f"{base_url}/auth/register", json=user)

        with allure.step("Проверяем успешный статус и тело ответа"):
            assert response.status_code == 200
            body = response.json()
            assert body["success"] is True
            assert body["user"]["email"] == user["email"]

    @allure.title("Нельзя создать пользователя с уже существующим логином (email)")
    def test_create_user_duplicate(self, base_url, generate_user):
        user = generate_user()

        with allure.step("Регистрируем пользователя первый раз"):
            first_response = requests.post(f"{base_url}/auth/register", json=user)
            assert first_response.status_code == 200

        with allure.step("Пытаемся зарегистрировать пользователя второй раз с тем же email"):
            second_response = requests.post(f"{base_url}/auth/register", json=user)

        with allure.step("Проверяем, что сервер вернул 403 и сообщение 'User already exists'"):
            assert second_response.status_code == 403
            body = second_response.json()
            assert body["success"] is False
            assert body["message"] == "User already exists"

    @allure.title("Нельзя создать пользователя без одного из обязательных полей")
    def test_create_user_without_required_field(self, base_url, generate_user):
        user = generate_user()
        user.pop("name")

        with allure.step("Отправляем запрос на регистрацию без имени"):
            response = requests.post(f"{base_url}/auth/register", json=user)

        with allure.step(
            "Проверяем, что вернулся 403 и сообщение об обязательных полях"
        ):
            assert response.status_code == 403
            body = response.json()
            assert body["success"] is False
            assert body["message"] == "Email, password and name are required fields"