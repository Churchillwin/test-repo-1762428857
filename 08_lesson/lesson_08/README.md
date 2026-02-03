## Запуск автотестов

1. Установка зависимостей
pip install -r requirements.txt

2. Установка переменных окружения
export YOUGILE_TOKEN=ваш_api_токен
export YOUGILE_ADMIN_ID=uuid_админ_пользователя

3. Запуск тестов
PYTHONPATH=08_lesson pytest 08_lesson -v