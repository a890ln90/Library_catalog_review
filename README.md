# Library Catalog

REST API каталога книг на FastAPI и PostgreSQL.

## Требования

- Python 3.11+
- [Poetry](https://python-poetry.org/)

## Установка

```bash
poetry install
```

## Настройка

В корне проекта файл `.env` с переменными окружения, в том числе `DATABASE_URL` (async PostgreSQL, например `postgresql+asyncpg://postgres:postgres@localhost:5433/library_catalog`).

PostgreSQL для разработки:

```bash
docker compose up -d
```

## Запуск

```bash
poetry run uvicorn src.library_catalog.main:app --reload --host 0.0.0.0 --port 8000
```

Swagger: http://localhost:8000/docs
