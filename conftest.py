import pytest
import requests

from data.handlers import Urls, Handlers
from data.user_data import User


@pytest.fixture(scope="function")
def create_user():
    payload = User.create_data_user()
    login_data = payload.copy()
    del login_data["name"]
    response = requests.post(f"{Urls.MAIN_URL}{Handlers.CREATE_USER}", data=payload)
    token = response.json()["accessToken"]
    yield response, payload, login_data, token
    requests.delete(f"{Urls.MAIN_URL}{Handlers.DELETE_USER}", headers={'Authorization': f'{token}'})

@pytest.fixture(scope="function")
def registered_user():
    """Фикстура для регистрации пользователя"""
    user_data = User.create_data_user()
    response = requests.post(f"{Urls.MAIN_URL}{Handlers.CREATE_USER}", data=user_data)
    assert response.status_code == 200 and response.json()["success"] is True
    return user_data