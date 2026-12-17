# Unknown Gogol | Неизвестный Гоголь

[English](#english) | [Русский](#русский)

---

## English

### About the Project

**Unknown Gogol** is an independent digital library dedicated to the lesser-known and unfinished literary works of Nikolai Vasilyevich Gogol (1809–1852).

The library contains 12 literary works, including unfinished stories, fragments and literary drafts, presented through a responsive and comfortable reading interface.

### Features

- Dynamic collection of literary works
- Individual reading pages with unique URLs
- Adjustable reading font size
- Sentence-level bookmarks
- Persistent reading preferences using localStorage
- Responsive desktop and mobile layout
- Django administration panel
- Administrator-only navigation button
- PostgreSQL database
- Environment-based configuration

### Tech Stack

- Python
- Django 5.2
- PostgreSQL
- Django ORM
- HTML5
- CSS3
- JavaScript
- Pillow
- python-dotenv

### Local Installation

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Create a PostgreSQL database.
5. Create a `.env` file using `.env.example` as a reference.
6. Apply database migrations:

   `python manage.py migrate`

7. Create an administrator account:

   `python manage.py createsuperuser`

8. Start the development server:

   `python manage.py runserver`

9. Open `http://127.0.0.1:8000/` in your browser.
10. Add literary works and covers through the administration panel.

### Project Purpose

Unknown Gogol is a personal educational and literary project developed to gain practical experience in Python backend development, relational databases, Django architecture and full-cycle web application development.

The project also aims to introduce readers to the lesser-known literary heritage of Nikolai Gogol.

### Project Status

**Version 1.0.0 — preparing for public release.**

---

## Русский

### О проекте

**«Неизвестный Гоголь»** — независимая электронная библиотека, посвящённая малоизвестным и незавершённым произведениям Николая Васильевича Гоголя (1809–1852).

Коллекция включает 12 литературных произведений: незавершённые повести, отрывки и черновые наброски, представленные в удобном и адаптивном интерфейсе для чтения.

### Функциональность

- Динамическая коллекция литературных произведений
- Отдельные страницы чтения с уникальными URL
- Изменение размера шрифта
- Закладки на уровне отдельных предложений
- Сохранение настроек чтения через localStorage
- Адаптация под компьютеры и мобильные устройства
- Административная панель Django
- Кнопка перехода в админ-панель, доступная суперпользователю
- База данных PostgreSQL
- Конфигурация через переменные окружения

### Стек технологий

- Python
- Django 5.2
- PostgreSQL
- Django ORM
- HTML5
- CSS3
- JavaScript
- Pillow
- python-dotenv

### Локальная установка

1. Клонируйте репозиторий.
2. Создайте и активируйте виртуальное окружение Python.
3. Установите зависимости:

   `pip install -r requirements.txt`

4. Создайте базу данных PostgreSQL.
5. Создайте файл `.env`, используя `.env.example` в качестве примера.
6. Выполните миграции:

   `python manage.py migrate`

7. Создайте учётную запись администратора:

   `python manage.py createsuperuser`

8. Запустите сервер разработки:

   `python manage.py runserver`

9. Откройте в браузере `http://127.0.0.1:8000/`.
10. Добавьте литературные произведения и обложки через административную панель.

### Цель проекта

«Неизвестный Гоголь» — самостоятельный учебный и литературный проект, созданный для получения практического опыта в Python Backend-разработке, работе с реляционными базами данных, архитектурой Django и полным циклом разработки веб-приложений.

Проект также призван познакомить читателей с малоизвестными страницами литературного наследия Николая Васильевича Гоголя.

### Статус проекта

**Версия 1.0.0 — подготовка к публичному релизу.**