import pytest
import requests
import logging
from utils import generate_user_payload, get_ingredient_ids
from settings import REGISTER_URL, USER_URL

logger = logging.getLogger(__name__)

@pytest.fixture(scope='function')
def fresh_user():
    """
    Фикстура создаёт временного пользователя перед тестом и удаляет после.
    Возвращает словарь с данными пользователя (email, password, name) и токен.
    """
    # Генерируем уникальные данные
    user_data = generate_user_payload()

    # Регистрируем пользователя
    response = requests.post(REGISTER_URL, json=user_data)
    if response.status_code != 200:
        raise Exception(f"Не удалось создать пользователя: {response.text}")
    resp_json = response.json()
    access_token = resp_json['accessToken']
    created_user = resp_json['user']  # содержит email и name

    logger.info(f"Создан временный пользователь: {created_user['email']}")

    # Возвращаем данные для теста (включая исходный пароль, так как он не возвращается)
    yield {
        "email": created_user['email'],
        "password": user_data['password'],  # пароль из запроса
        "name": created_user['name'],
        "token": access_token
    }

    # Удаляем пользователя после теста
    headers = {'Authorization': access_token}
    delete_response = requests.delete(USER_URL, headers=headers)
    if delete_response.status_code != 202:  # ожидаем 202 Accepted
        logger.warning(f"Не удалось удалить пользователя {created_user['email']}: {delete_response.text}")

@pytest.fixture(scope='session')
def ingredient_ids():
    """
    Фикстура получает список валидных ID ингредиентов один раз за сессию.
    """
    return get_ingredient_ids()