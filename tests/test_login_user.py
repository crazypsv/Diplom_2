import allure
import requests

from data.handlers import Urls, Handlers
from data.user_data import User


@allure.suite('Авторизация пользователя')
class Testlogin:

    @allure.description('При авторизация под пользователем, который есть в системе, происходит успешная авторизация')
    @allure.title('Авторизация под пользователем, который есть в системе')
    def test_login_user(self):
        response = requests.post(f'{Urls.MAIN_URL}{Handlers.LOGIN}', data=User.data_correct)
        assert response.status_code == 200 and response.json().get('success') == True

    @pytest.mark.parametrize("login_data", [User.wrong_username_data(), User.wrong_password_data()])
    @allure.suite("Авторизация пользователя")
    class TestLoginUser:

        @allure.description("Авторизация с некорректными данными")
        @allure.title("Авторизация с некорректным логином или паролем")
        def test_login_user_error(self, login_data):
            response = requests.post(f"{Urls.MAIN_URL}{Handlers.LOGIN}", data=login_data)
            assert response.status_code == 401 and response.json().get('success') is False