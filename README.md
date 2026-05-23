# GPT-PET-TODO

Backend API для Todo-приложения на FastAPI.

Проект выполняется по этапам. Сейчас реализовано базовое FastAPI-приложение с router-структурой и health-check endpoint.

## Стек

- Python
- FastAPI
- Pydantic
- Pydantic Settings
- Uvicorn
- Pytest
- HTTPX

## Установка

Создать и активировать виртуальное окружение:

```bash
python -m venv myvenv
myvenv\Scripts\activate
```

Установить зависимости:

```bash
pip install -r requirements.txt
```

## Переменные окружения

Пример переменных находится в `.env.example`:

```env
APP_NAME=Todo API
DEBUG=true
```

Файл `.env` используется локально и не должен попадать в Git.

## Запуск приложения

```bash
uvicorn app.main:app --reload
```

После запуска приложение будет доступно по адресу:

```text
http://127.0.0.1:8000
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Endpoints

| Method | Path      | Description          |
| ------ | --------- | -------------------- |
| GET    | `/`       | Информация об API    |
| GET    | `/health` | Проверка состояния API |

## Запуск тестов

```bash
pytest
```

## Текущий статус

Этап 2: базовое FastAPI-приложение.

Готово:

- создано FastAPI-приложение;
- добавлена базовая конфигурация через переменные окружения;
- добавлена router-структура;
- реализованы endpoints `GET /` и `GET /health`;
- добавлены тесты для базовых endpoints;
- настроен `pytest.ini` для запуска тестов.

Пока не реализовано:

- CRUD;
- endpoints для задач и категорий;
- PostgreSQL;
- SQLAlchemy;
- Alembic;
- Docker;
- авторизация.
