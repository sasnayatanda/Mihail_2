# settings.py – все эндпоинты API

BASE_URL = 'https://stellarburgers.education-services.ru'

# Авторизация и пользователи
REGISTER_PATH = '/api/auth/register'
LOGIN_PATH = '/api/auth/login'
USER_PATH = '/api/auth/user'
LOGOUT_PATH = '/api/auth/logout'
TOKEN_PATH = '/api/auth/token'

# Заказы
ORDERS_PATH = '/api/orders'
ALL_ORDERS_PATH = '/api/orders/all'

# Ингредиенты
INGREDIENTS_PATH = '/api/ingredients'

# Сброс пароля
PASSWORD_RESET_PATH = '/api/password-reset'
PASSWORD_RESET_CONFIRM_PATH = '/api/password-reset/reset'

# Полные URL
REGISTER_URL = BASE_URL + REGISTER_PATH
LOGIN_URL = BASE_URL + LOGIN_PATH
USER_URL = BASE_URL + USER_PATH
LOGOUT_URL = BASE_URL + LOGOUT_PATH
TOKEN_URL = BASE_URL + TOKEN_PATH
ORDERS_URL = BASE_URL + ORDERS_PATH
ALL_ORDERS_URL = BASE_URL + ALL_ORDERS_PATH
INGREDIENTS_URL = BASE_URL + INGREDIENTS_PATH
PASSWORD_RESET_URL = BASE_URL + PASSWORD_RESET_PATH
PASSWORD_RESET_CONFIRM_URL = BASE_URL + PASSWORD_RESET_CONFIRM_PATH