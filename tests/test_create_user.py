import pytest
import allure
import requests

from data.handlers import Urls, Handlers
from data.user_data import User


@allure.suite('Создание пользователя')
class TestCreateUser:

    @allure.description('Создание нового пользователя')
    @allure.title('Создание нового пользователя')
    def test_create_new_user_success(self):
        with allure.step("Генерация данных нового пользователя"):
            user_data = User.create_data_user()

        with allure.step("POST-запрос на создание нового пользователя"):
            response = requests.post(f"{Urls.MAIN_URL}{Handlers.CREATE_USER}", data=user_data)

        with allure.step("Проверка статуса ответа и подтверждения успеха создания пользователя"):
            assert response.status_code == 200 and response.json()["success"] is True

    @allure.description("При создании дублирующего пользователя проверяем, что код ответа: 403")
    @allure.title("Создание пользователя, который уже есть в системе")
    def test_create_double_user_error(self, registered_user):
        with allure.step("Регистрация дублирующего пользователя"):
            response = requests.post(f"{Urls.MAIN_URL}{Handlers.CREATE_USER}", data=registered_user)

        with allure.step("Проверка статуса ответа и сообщения об ошибке"):
            assert response.status_code == 403 and 'User already exists' in response.text

    @allure.description('При создании пользователя с некорректными данными проверяем, что код ответа: 403')
    @allure.title('Создание пользователя с некорректными данными/незаполненными обязательными полями')
    @pytest.mark.parametrize("user_data", [
        User.data_without_email,
        User.data_without_password,
        User.data_without_name
    ])
    def test_create_user_incorrect_data(self, user_data):
        with allure.step("POST-запрос на создание пользователя с некорректными данными"):
            response = requests.post(f"{Urls.MAIN_URL}{Handlers.CREATE_USER}", data=user_data)

        with allure.step("Проверка статуса ответа и сообщения об ошибке"):
            assert response.status_code == 403 and 'Email, password and name are required fields' in response.text