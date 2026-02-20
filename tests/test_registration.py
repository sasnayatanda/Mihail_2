import pytest
import requests
import allure
from settings import REGISTER_URL
from utils import generate_user_payload, ERROR_MESSAGES

@allure.feature('Регистрация пользователя')
class TestUserRegistration:

    @allure.title('Успешная регистрация нового пользователя')
    def test_register_new_user_success(self):
        payload = generate_user_payload()
        response = requests.post(REGISTER_URL, json=payload)

        assert response.status_code == 200
        data = response.json()
        assert data['success'] is True
        assert 'accessToken' in data
        assert 'refreshToken' in data
        assert data['user']['email'] == payload['email']
        assert data['user']['name'] == payload['name']

    @allure.title('Регистрация пользователя, который уже существует')
    def test_register_existing_user_fails(self, fresh_user):
        # fresh_user уже создал пользователя, пробуем зарегистрировать с тем же email
        existing_email = fresh_user['email']
        payload = {
            "email": existing_email,
            "password": "any_password",  # пароль может быть любым
            "name": "Any Name"
        }
        response = requests.post(REGISTER_URL, json=payload)

        assert response.status_code == 403
        data = response.json()
        assert data['success'] is False
        assert data['message'] == ERROR_MESSAGES['user_exists']

    @allure.title('Регистрация с отсутствующим обязательным полем')
    @pytest.mark.parametrize('missing_field', ['email', 'password', 'name'])
    def test_register_missing_field_fails(self, missing_field):
        full_payload = generate_user_payload()
        # Удаляем одно поле
        invalid_payload = full_payload.copy()
        del invalid_payload[missing_field]

        response = requests.post(REGISTER_URL, json=invalid_payload)

        assert response.status_code == 403
        data = response.json()
        assert data['success'] is False
        assert data['message'] == ERROR_MESSAGES['required_fields']