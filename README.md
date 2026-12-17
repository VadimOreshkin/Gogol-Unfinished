# Unknown Gogol | Неизвестный Гоголь

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2-092E20?style=flat-square&logo=django)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-222222?style=flat-square&logo=github)
![Version](https://img.shields.io/badge/version-1.0.0-success?style=flat-square)

**[Live Website | Открыть библиотеку](https://vadimoreshkin.github.io/Gogol-Unfinished/)**

[English](#english) | [Русский](#русский)

---

## English

### About the Project

**Unknown Gogol** is an independent digital library dedicated to the lesser-known and unfinished literary works of Nikolai Vasilyevich Gogol (1809–1852).

The collection contains 12 literary works, including unfinished stories, fragments and literary drafts, presented through a responsive and comfortable reading interface.

### Screenshots

**Library homepage**

![Desktop homepage](screenshots/desktop-home.png)

**Reading interface**

![Desktop reader](screenshots/desktop-reader.png)

**Mobile version**

<img src="screenshots/mobile-reader.png" width="300" alt="Mobile reading interface">

### Features

- Collection of 12 literary works
- Individual reading pages with unique slug-based URLs
- Adjustable reading font size
- Sentence-level bookmarks
- Persistent reading preferences using localStorage
- Responsive desktop and mobile layouts
- Django administration panel for content management
- Administrator-only navigation button
- PostgreSQL database integration
- Environment-based configuration
- Automated static website export
- XML sitemap and Google Search Console verification

### Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Django 5.2 | Web framework |
| PostgreSQL | Relational database |
| Django ORM | Database interaction |
| HTML5 & CSS3 | Interface and responsive layout |
| JavaScript | Interactive reading features |
| Pillow | Image support |
| python-dotenv | Environment configuration |
| django-distill | Static website generation |
| Git & GitHub | Version control |
| GitHub Pages | Public website hosting |

### Architecture

The project consists of two versions:

- **Local application:** a Django application connected to PostgreSQL, with dynamic content management through the Django administration panel.
- **Public website:** a static export of the Django application, hosted on GitHub Pages.

The public version does not require a running Django server or a remote database. Reading preferences and bookmarks are stored locally in the reader's browser.

### Project Structure

```
Gogol_project/
├── config/
├── stories/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── docs/
├── screenshots/
├── .env.example
├── .gitignore
├── manage.py
├── publish.py
├── requirements.txt
└── README.md
```

### Local Installation

Clone the repository:

```bash
git clone https://github.com/VadimOreshkin/Gogol-Unfinished.git
cd Gogol-Unfinished
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a PostgreSQL database and configure a `.env` file using `.env.example` as a reference.

Apply database migrations:

```bash
python manage.py migrate
```

Create an administrator account:

```bash
python manage.py createsuperuser
```

Start the development server:

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

Add literary works and covers through the administration panel at http://127.0.0.1:8000/admin/.

The local database, credentials and original media directory are not included in the repository. A fresh installation requires content to be added separately.

### Publishing Updates

After updating the local library, generate the static website:

```bash
python publish.py
```

The script exports Django pages, copies media files, adjusts URLs for GitHub Pages and preserves existing Google verification and sitemap files during a successful export.

Review the generated files before committing and pushing changes to the `main` branch.

GitHub Pages publishes the website from the `docs/` directory.

The sitemap must be updated manually when the collection changes.

### Literary References

- [Russian Virtual Library — Nikolai Gogol](https://rvb.ru/gogol/)
- [Russian Wikisource — Nikolai Gogol's literary fragments](https://ru.wikisource.org/wiki/Отрывки_(Гоголь))

These resources provide literary and bibliographic reference material.

### Project Purpose

Unknown Gogol is a personal educational and literary project developed to gain practical experience in Python backend development, relational databases, Django architecture, version control and full-cycle web application development.

The project also aims to introduce readers to the lesser-known literary heritage of Nikolai Gogol.

### Project Status

**Version 1.0.0 — publicly available.**

---

## Русский

### О проекте

**«Неизвестный Гоголь»** — независимая электронная библиотека, посвящённая малоизвестным и незавершённым произведениям Николая Васильевича Гоголя (1809–1852).

Коллекция включает 12 литературных произведений: незавершённые повести, отрывки и черновые наброски, представленные в удобном и адаптивном интерфейсе для чтения.

### Скриншоты

[Главная страница](screenshots/desktop-home.png) · [Интерфейс чтения](screenshots/desktop-reader.png) · [Мобильная версия](screenshots/mobile-reader.png)

### Функциональность

- Коллекция из 12 литературных произведений
- Отдельные страницы чтения с уникальными URL на основе slug
- Изменение размера шрифта
- Закладки на уровне отдельных предложений
- Сохранение настроек чтения через localStorage
- Адаптация под компьютеры и мобильные устройства
- Административная панель Django для управления содержимым
- Кнопка перехода в админ-панель, доступная суперпользователю
- Интеграция с базой данных PostgreSQL
- Конфигурация через переменные окружения
- Автоматизированный экспорт статического сайта
- XML-карта сайта и подтверждение владения в Google Search Console

### Стек технологий

| Технология | Назначение |
|---|---|
| Python | Backend-разработка |
| Django 5.2 | Веб-фреймворк |
| PostgreSQL | Реляционная база данных |
| Django ORM | Взаимодействие с базой данных |
| HTML5 и CSS3 | Интерфейс и адаптивная вёрстка |
| JavaScript | Интерактивные функции чтения |
| Pillow | Поддержка изображений |
| python-dotenv | Конфигурация окружения |
| django-distill | Генерация статического сайта |
| Git и GitHub | Контроль версий |
| GitHub Pages | Хостинг публичной версии |

### Архитектура

Проект представлен в двух версиях:

- **Локальная версия:** полноценное Django-приложение с базой данных PostgreSQL и динамическим управлением содержимым через административную панель.
- **Публичная версия:** статический экспорт Django-приложения, размещённый на GitHub Pages.

Для работы публичной версии не требуется запущенный Django-сервер или удалённая база данных. Настройки чтения и закладки сохраняются непосредственно в браузере пользователя.

### Локальная установка

Клонируйте репозиторий:

```bash
git clone https://github.com/VadimOreshkin/Gogol-Unfinished.git
cd Gogol-Unfinished
```

Создайте виртуальное окружение:

```bash
python -m venv .venv
```

Активируйте его в Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Установите зависимости:

```bash
pip install -r requirements.txt
```

Создайте базу данных PostgreSQL и настройте файл `.env`, используя `.env.example` в качестве примера.

Выполните миграции:

```bash
python manage.py migrate
```

Создайте учётную запись администратора:

```bash
python manage.py createsuperuser
```

Запустите сервер разработки:

```bash
python manage.py runserver
```

Откройте в браузере http://127.0.0.1:8000/.

Добавьте литературные произведения и обложки через административную панель по адресу http://127.0.0.1:8000/admin/.

Локальная база данных, конфиденциальные настройки и исходная папка медиафайлов не входят в репозиторий. При новой установке содержимое библиотеки необходимо добавить отдельно.

### Публикация обновлений

После внесения изменений в локальную библиотеку выполните:

```bash
python publish.py
```

Скрипт экспортирует страницы Django, копирует медиафайлы, адаптирует ссылки для GitHub Pages и сохраняет существующие файлы подтверждения Google и карту сайта при успешном экспорте.

Перед созданием коммита и отправкой изменений в ветку `main` необходимо проверить результат экспорта.

Публичная версия автоматически размещается на GitHub Pages из директории `docs/`.

При изменении состава коллекции карту сайта необходимо обновлять вручную.

### Литературные источники

- [Русская виртуальная библиотека — Н. В. Гоголь](https://rvb.ru/gogol/)
- [Викитека — отрывки произведений Н. В. Гоголя](https://ru.wikisource.org/wiki/Отрывки_(Гоголь))

Ресурсы для обращения к литературным текстам и библиографическим сведениям.

### Цель проекта

«Неизвестный Гоголь» — самостоятельный учебный и литературный проект, созданный для получения практического опыта в Python Backend-разработке, работе с реляционными базами данных, архитектуре Django, контроле версий и полном цикле разработки веб-приложений.

Проект также призван познакомить читателей с малоизвестными страницами литературного наследия Николая Васильевича Гоголя.

### Статус проекта

**Версия 1.0.0 — публично доступна.**

---

*Nikolai Vasilyevich Gogol · 1809–1852*

*An independent educational and literary project.*