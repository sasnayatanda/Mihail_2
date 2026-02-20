import requests
import random
import string
from settings import INGREDIENTS_URL

def generate_random_string(length=8):
    """Генерация случайной строки из букв и цифр."""
    letters = string.ascii_lowercase + string.digits
    return ''.join(random.choice(letters) for _ in range(length))

def generate_unique_email():
    """Генерация уникального email."""
    return f"{generate_random_string(10)}@example.com"

def generate_user_payload():
    """Генерация данных нового пользователя."""
    return {
        "email": generate_unique_email(),
        "password": generate_random_string(10),
        "name": "User_" + generate_random_string(5)
    }

def get_ingredient_ids():
    """
    Получение списка валидных ID ингредиентов через API.
    Возвращает список строк.
    """
    response = requests.get(INGREDIENTS_URL)
    response.raise_for_status()  # если статус не 200, упадёт с ошибкой
    data = response.json()
    # Предполагаем, что API возвращает список ингредиентов в поле 'data'
    return [item['_id'] for item in data['data']]

# Константы с сообщениями об ошибках (в соответствии с документацией)
ERROR_MESSAGES = {
    "required_fields": "Email, password and name are required fields",
    "user_exists": "User already exists",
    "invalid_credentials": "email or password are incorrect",
    "ingredients_required": "Ingredient ids must be provided",
    "unauthorized": "You should be authorised"
}