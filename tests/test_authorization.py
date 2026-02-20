import pytest
import requests
import allure
from settings import LOGIN_URL
from utils import generate_user_payload, ERROR_MESSAGES

@allure.feature('Авторизация пользователя')
class TestUserAuthorization:

    @allure.title('Успешный вход под существующим пользователем')
    def test_login_existing_user_success(self, fresh_user):
        payload = {
            "email": fresh_user['email'],
            "password": fresh_user['password']
        }
        response = requests.post(LOGIN_URL, json=payload)

        assert response.status_code == 200
        data = response.json()
        assert data['success'] is True
        assert 'accessToken' in data
        assert 'refreshToken' in data
        assert data['user']['email'] == fresh_user['email']
        assert data['user']['name'] == fresh_user['name']

    @allure.title('Вход с неверным паролем')
    def test_login_wrong_password_fails(self, fresh_user):
        payload = {
            "email": fresh_user['email'],
            "password": "wrong_password"
        }
        response = requests.post(LOGIN_URL, json=payload)

        assert response.status_code == 401
        data = response.json()
        assert data['success'] is False
        assert data['message'] == ERROR_MESSAGES['invalid_credentials']

    @allure.title('Вход с несуществующим email')
    def test_login_nonexistent_email_fails(self):
        payload = {
            "email": "nonexistent@example.com",
            "password": "any_password"
        }
        response = requests.post(LOGIN_URL, json=payload)

        assert response.status_code == 401
        data = response.json()
        assert data['success'] is False
        assert data['message'] == ERROR_MESSAGES['invalid_credentials']

    @allure.title('Вход с отсутствующим полем')
    @pytest.mark.parametrize('missing_field', ['email', 'password'])
    def test_login_missing_field_fails(self, missing_field):
        # Берем данные существующего пользователя, но убираем одно поле
        # Для чистоты эксперимента создадим пользователя через fresh_user?
        # Но fresh_user создаёт пользователя, а мы не хотим его использовать в этом тесте,
        # т.к. проверяем только структуру запроса. Можно взять любые данные.
        full_payload = {
            "email": "some@example.com",
            "password": "some_password"
        }
        invalid_payload = full_payload.copy()
        del invalid_payload[missing_field]

        response = requests.post(LOGIN_URL, json=invalid_payload)

        assert response.status_code == 401
        data = response.json()
        assert data['success'] is False
        assert data['message'] == ERROR_MESSAGES['invalid_credentials']