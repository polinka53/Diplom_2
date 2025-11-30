import allure
import requests


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Заказ можно создать с авторизацией и ингредиентами")
    def test_create_order_with_auth_and_ingredients(
        self, base_url, auth_headers, ingredients_ids
    ):
        ingredients = ingredients_ids[:2]

        with allure.step("Отправляем запрос на создание заказа с авторизацией"):
            response = requests.post(
                f"{base_url}/orders",
                json={"ingredients": ingredients},
                headers=auth_headers,
            )

        with allure.step("Проверяем успешный ответ"):
            assert response.status_code == 200
            body = response.json()
            assert body["success"] is True
            assert "name" in body
            assert "order" in body
            assert "number" in body["order"]

    @allure.title("Заказ можно создать без авторизации, но с ингредиентами")
    def test_create_order_without_auth_but_with_ingredients(
        self, base_url, ingredients_ids
    ):
        ingredients = ingredients_ids[:2]

        with allure.step("Отправляем запрос на создание заказа без авторизации"):
            response = requests.post(
                f"{base_url}/orders",
                json={"ingredients": ingredients},
            )

        with allure.step("Проверяем, что заказ создан"):
            assert response.status_code == 200
            body = response.json()
            assert body["success"] is True
            assert "order" in body

    @allure.title("Нельзя создать заказ без ингредиентов (без авторизации)")
    def test_create_order_without_ingredients(self, base_url):
        with allure.step("Отправляем запрос с пустым списком ингредиентов без авторизации"):
            response = requests.post(
                f"{base_url}/orders",
                json={"ingredients": []},
            )

        with allure.step(
            "Проверяем код 400 и сообщение 'Ingredient ids must be provided'"
        ):
            assert response.status_code == 400
            body = response.json()
            assert body["success"] is False
            assert body["message"] == "Ingredient ids must be provided"

    @allure.title("Нельзя создать заказ без ингредиентов (с авторизацией)")
    def test_create_order_without_ingredients_with_auth(
        self, base_url, auth_headers
    ):
        with allure.step("Отправляем запрос с пустым списком ингредиентов c авторизацией"):
            response = requests.post(
                f"{base_url}/orders",
                json={"ingredients": []},
                headers=auth_headers,
            )

        with allure.step(
            "Проверяем код 400 и сообщение 'Ingredient ids must be provided'"
        ):
            assert response.status_code == 400
            body = response.json()
            assert body["success"] is False
            assert body["message"] == "Ingredient ids must be provided"

    @allure.title("Нельзя создать заказ с невалидным хешем ингредиента")
    def test_create_order_with_invalid_ingredient_hash(
        self, base_url, ingredients_ids
    ):
        invalid_ingredients = ["invalid_ingredient_id"] + ingredients_ids[:1]

        with allure.step("Отправляем запрос с невалидным id ингредиента"):
            response = requests.post(
                f"{base_url}/orders",
                json={"ingredients": invalid_ingredients},
            )

        with allure.step("Проверяем, что сервер вернул 500 Internal Server Error"):
            assert response.status_code == 500