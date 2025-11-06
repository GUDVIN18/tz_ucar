# incidents
Микросервис с запросами для Инцидентов

# Создать миграцию alembic
alembic revision --autogenerate -m "init incidents table"

# Применить миграцию alembic
alembic upgrade head


# Запуск (локальный)
### Переходим в терминал, создаем .venv и устанавливаем зависимости
python3.10 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
### Запускаем
uvicorn main:app --reload


# Запуск через Docker
docker build -t tz_app .
## Запустите контейнер:
docker run -d -p 8000:8000 tz_app

# Endpoint
#### post - /incidents/
#### get - /incidents/
#### put - /incidents/{incident_id}
