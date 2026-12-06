# DjangoProject - Интернет-магазин Skystore

## Описание
Учебный проект интернет-магазина, разрабатываемый в рамках курса по Python (Django).

## Технологии
- Python 3.14
- Django 6.1.1
- PostgreSQL (база данных)
- Bootstrap 5 (CDN)
- Pillow (работа с изображениями)
- python-dotenv (работа с переменными окружения)

## Установка и запуск

1. Клонируйте репозиторий.
2. Установите зависимости: `poetry install` (или `pip install -r requirements.txt`).
3. Создайте файл `.env` в корне проекта (по примеру `.env.example`) и укажите данные для подключения к PostgreSQL.
4. Создайте базу данных `skystore_db` в PostgreSQL (если её нет).
5. Примените миграции: `python manage.py migrate`.
6. Запустите сервер: `python manage.py runserver`.

## Структура проекта
- `catalog/` — основное приложение (модели Product и Category, шаблоны, админка, кастомные команды).
- `config/` — настройки проекта.
- `screenshots/` — скриншоты выполнения запросов в Django shell (для сдачи ДЗ).
- `catalog/fixtures/` — фикстуры для загрузки тестовых данных.

## Кастомные команды
- `python manage.py load_test_data` — удаляет старые данные и загружает новые тестовые категории и продукты.