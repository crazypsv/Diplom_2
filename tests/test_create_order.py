import allure
import requests

from data.handlers import Urls, Handlers
from data.ingredients_data import Ingredient


@allure.suite("Создание заказа")
class TestCreateOrder:

    @allure.description("Авторизованный пользователь создает заказ с валидными ингредиентами.")
    @allure.title("Создание заказа авторизованным пользователем")
    def test_create_order_with_auth(self, create_user):
        token = {'Authorization': create_user[3]}
        with allure.step("POST-запрос на создание заказа с правильным набором ингредиентов"):
            r = requests.post(f"{Urls.MAIN_URL}{Handlers.MAKE_ORDER}", headers=token, data=Ingredient.correct_ingredients_data)
        with allure.step("Проверка, что заказ создан"):
            assert r.status_code == 200 and r.json().get("success") is True

    @allure.description("Создание заказа без авторизации.")
    @allure.title("Создание заказа неавторизованным пользователем")
    def test_create_order_not_auth(self):
        with allure.step("POST-запрос на создание заказа без авторизации"):
            r = requests.post(f"{Urls.MAIN_URL}{Handlers.MAKE_ORDER}", data=Ingredient.correct_ingredients_data)
        with allure.step("Проверка возможности создания заказа без авторизации"):
            assert r.status_code == 200 and r.json().get("success") is True

    @allure.description("Нельзя создать заказ без выбора ингредиентов.")
    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self):
        with allure.step("POST-запрос на создание заказа без передачи ингредиентов"):
            r = requests.post(f"{Urls.MAIN_URL}{Handlers.MAKE_ORDER}")
        with allure.step("Проверка ошибки отсутствия ингредиентов"):
            assert r.status_code == 400 and r.json()['message'] == "Ingredient ids must be provided"

    @allure.description("Сервер должен вернуть ошибку при передаче неверного набора ингредиентов.")
    @allure.title("Создание заказа с некорректными ингредиентами")
    def test_create_order_invalid_hash_ingredient(self):
        with allure.step("POST-запрос на создание заказа с неверными данными об ингредиентах"):
            response = requests.post(Urls.MAIN_URL + Handlers.MAKE_ORDER, headers=Handlers.headers,
                                     json=Ingredient.incorrect_ingredients_data)
        with allure.step("Проверка возврата внутренней ошибки сервера"):
            assert response.status_code == 500 and 'Internal Server Error' in response.text