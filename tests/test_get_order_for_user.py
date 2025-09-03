import allure
import requests

from data.handlers import Urls, Handlers
from data.ingredients_data import Ingredient


@allure.suite("Получение доступных заказов по пользователю")
class TestGetOrderUser:

    @allure.description("Получение списка заказов авторизованного пользователя")
    @allure.title("Получение доступных заказов авторизованного пользователя")
    def test_get_order_user_with_auth(self, create_user):
        token = {'Authorization': create_user[3]}

        with allure.step("Создание заказа авторизованным пользователем"):
            requests_create_order = requests.post(f"{Urls.MAIN_URL}{Handlers.MAKE_ORDER}", headers=token, data=Ingredient.correct_ingredients_data)

        with allure.step("Запрос на получение списка заказов авторизованного пользователя"):
            response_get_order = requests.get(f"{Urls.MAIN_URL}{Handlers.GET_ORDERS}", headers=token)

        with allure.step("Проверка соответствия номера заказа в списке полученных заказов"):
            assert response_get_order.status_code == 200 and response_get_order.json()['orders'][0]['number'] == requests_create_order.json()['order']['number']

    @allure.description("Проверка невозможности получения заказов неавторизованным пользователем")
    @allure.title("Получение заказов пользователя если пользователь не авторизован")
    def test_get_order_user_not_auth(self):
        with allure.step("GET-запрос на получение списка заказов без авторизации"):
            r = requests.get(f"{Urls.MAIN_URL}{Handlers.GET_ORDERS}")

        with allure.step("Проверка статуса ответа и сообщения об ошибке"):
            assert r.status_code == 401 and r.json()['message'] == "You should be authorised"