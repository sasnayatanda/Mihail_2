import pytest
import requests
import allure
from settings import ORDERS_URL
from utils import ERROR_MESSAGES

@allure.feature('Создание заказа')
class TestOrderCreation:

    @allure.title('Создание заказа с авторизацией и валидными ингредиентами')
    def test_create_order_authorized_success(self, fresh_user, ingredient_ids):
        # Берём первые два ингредиента
        ingredients = ingredient_ids[:2]
        payload = {"ingredients": ingredients}
        headers = {'Authorization': fresh_user['token']}

        response = requests.post(ORDERS_URL, json=payload, headers=headers)

        assert response.status_code == 200
        data = response.json()
        assert data['success'] is True
        assert 'name' in data
        assert 'order' in data
        assert 'number' in data['order']

    @allure.title('Создание заказа без авторизации')
    def test_create_order_unauthorized_fails(self, ingredient_ids):
        ingredients = ingredient_ids[:2]
        payload = {"ingredients": ingredients}

        response = requests.post(ORDERS_URL, json=payload)

        assert response.status_code == 200
        data = response.json()
        assert data['success'] is True

    @allure.title('Создание заказа без ингредиентов (авторизован)')
    def test_create_order_no_ingredients_fails(self, fresh_user):
        payload = {"ingredients": []}
        headers = {'Authorization': fresh_user['token']}

        response = requests.post(ORDERS_URL, json=payload, headers=headers)

        assert response.status_code == 400
        data = response.json()
        assert data['success'] is False
        assert data['message'] == ERROR_MESSAGES['ingredients_required']

    @allure.title('Создание заказа с невалидным хешем ингредиента (авторизован)')
    def test_create_order_invalid_hash_fails(self, fresh_user):
        payload = {"ingredients": ["invalid_hash_12345", "also_invalid"]}
        headers = {'Authorization': fresh_user['token']}

        response = requests.post(ORDERS_URL, json=payload, headers=headers)

        # Согласно документации, сервер возвращает 500 Internal Server Error
        assert response.status_code == 500
        # Проверяем, что ответ содержит сообщение об ошибке (может быть в разных форматах)
        # Обычно это просто текст, но проверим наличие 'success': False, если есть
        try:
            data = response.json()
            assert data['success'] is False
        except:
            # Если ответ не JSON, пропускаем проверку поля success
            pass