# GPT-PET-TODO

Backend API для Todo-приложения на FastAPI.

Проект выполняется по этапам. Сейчас реализована только базовая инициализация проекта без CRUD, базы данных и бизнес-логики.

## Стек

- Python
- FastAPI
- Pydantic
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

## Запуск тестов

```bash
pytest
```

## Текущий статус

Этап 1: инициализация backend-проекта.

Готово:

- создана базовая структура проекта;
- добавлено FastAPI-приложение;
- подготовлен config-модуль;
- добавлены базовые зависимости;
- добавлены `.gitignore` и `.env.example`;
- подготовлена папка `tests`.

Пока не реализовано:

- CRUD;
- endpoints для задач и категорий;
- PostgreSQL;
- SQLAlchemy;
- Alembic;
- Docker;
- авторизация.
