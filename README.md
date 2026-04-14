# Лабораторная работа №4 — Подключение БД к web-приложению

Проект представляет собой web-приложение на **FastAPI**, подключённое к базе данных **SQLite** через **SQLAlchemy**.

## Возможности
- просмотр списка книг;
- получение книги по идентификатору;
- добавление новой книги;
- обновление существующей книги;
- удаление книги;
- просмотр статистики по базе данных.

## Стек технологий
- Python 3.11+
- FastAPI
- SQLAlchemy
- SQLite
- Uvicorn
- pytest

## Запуск проекта
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

## Тестирование
```bash
pytest
```

## Маршруты API
- `GET /books`
- `GET /books/{book_id}`
- `POST /books`
- `PUT /books/{book_id}`
- `DELETE /books/{book_id}`
- `GET /stats`

Документация доступна по адресу: `http://127.0.0.1:8000/docs`
