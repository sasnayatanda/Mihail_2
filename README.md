# Дипломный проект. Часть 2: Автотесты API для Stellar Burgers

## Описание
Проект содержит набор автоматических тестов для проверки API сервиса Stellar Burgers.  
Тесты покрывают сценарии:
- регистрации пользователя;
- авторизации пользователя;
- создания заказа.

## Технологии
- Python 3.9+
- pytest
- requests
- allure-pytest

## Запуск тестов и формирование отчёта Allure
1. Установите зависимости:
pip install -r requirements.txt

2. Запустите тесты с сохранением результатов Allure:
pytest tests/ --alluredir=allure_results -v


3. Сгенерируйте и откройте отчёт:
allure generate allure_results -o allure_report --clean
allure open allure_report


## Структура проекта
- `settings.py` – URL эндпоинтов.
- `utils.py` – генерация тестовых данных, получение ингредиентов.
- `conftest.py` – фикстуры (создание временного пользователя, получение ингредиентов).
- `tests/` – директория с тестами.