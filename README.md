# control-work-4
# Контрольная работа №4

## Установка
pip install -r requirements.txt

## Запуск
uvicorn app.main:app --reload

## Тесты
pytest -v

## Миграции
alembic revision --autogenerate -m "message"
alembic upgrade head