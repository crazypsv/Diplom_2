import allure
import requests

from data.handlers import Urls, Handlers
from data.user_data import User


@allure.suite('Изменение данных пользователя')
class TestChangingUserData:

    @allure.description("При попытке сменить email у авторизованного пользователя, изменение данных происходит успешно")
    @allure.title("Успешное изменение email авторизованного пользователя")
    def test_changing_user_email_with_auth(self, create_user):
        payload = {'email': User.create_data_user()["email"]}
        token = {'Authorization': create_user[3]}

        with allure.step("Отправляем PATCH-запрос на обновление email"):
            r = requests.patch(f"{Urls.MAIN_URL}{Handlers.CHANGE_USER_DATA}", headers=token, data=payload)

        with allure.step("Проверяем, что статус-кода равен 200 и новый email совпадает с отправленным значением"):
            assert r.status_code == 200 and r.json()['user']['email'] == payload["email"]

    @allure.description(
        "При попытке сменить password у авторизованного пользователя, изменение данных происходит успешно")
    @allure.title("Успешное изменение password авторизованного пользователя")
    def test_changing_user_password_with_auth(self, create_user):
        payload = {'password': User.create_data_user()["password"]}
        token = {'Authorization': create_user[3]}

        with allure.step("Отправляем PATCH-запрос на обновление пароля"):
            r = requests.patch(f"{Urls.MAIN_URL}{Handlers.CHANGE_USER_DATA}", headers=token, data=payload)

        with allure.step("Проверяем, что статус-код равен 200 и новый password совпадает с отправленным значением"):
            assert r.status_code == 200 and r.json().get("success") is True

    @allure.description("При попытке сменить name у авторизованного пользователя, изменение данных происходит успешно")
    @allure.title("Успешное изменение name авторизованного пользователя")
    def test_changing_user_name_with_auth(self, create_user):
        payload = {'name': User.create_data_user()["name"]}
        token = {'Authorization': create_user[3]}

        with allure.step("Отправляем PATCH-запрос на обновление имени"):
            r = requests.patch(f"{Urls.MAIN_URL}{Handlers.CHANGE_USER_DATA}", headers=token, data=payload)

        with allure.step("Проверяем, что статус-код равен 200 и новое имя соответствует переданному значению"):
            assert r.status_code == 200 and r.json()['user']['name'] == payload["name"]

    @allure.description("При попытке смены данных пользователя без авторизации, в ответе приходит статус-код 401")
    @allure.title("Изменение данных пользователя без авторизацией")
    def test_changing_user_data_not_auth(self):
        with allure.step("Отправляем PATCH-запрос без авторизационных данных"):
            r = requests.patch(f"{Urls.MAIN_URL}{Handlers.CHANGE_USER_DATA}", data=User.create_data_user())

        with allure.step("Проверяем, что статус-код равен 401 и сообщение об ошибке содержит 'You should be authorized'"):
            assert r.status_code == 401 and r.json()['message'] == 'You should be authorised'