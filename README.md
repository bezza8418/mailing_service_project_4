# Сервис управления рассылками

Курсовой проект на Django — веб-приложение для создания и управления email-рассылками.

## 🚀 Функциональность

### Часть 1. Базовый сервис
- ✅ Управление клиентами (CRUD)
- ✅ Управление сообщениями (CRUD)
- ✅ Управление рассылками (CRUD)
- ✅ Динамический статус рассылки (Создана / Запущена / Завершена)
- ✅ Отправка писем через интерфейс и командную строку
- ✅ Логирование попыток отправки
- ✅ Главная страница со статистикой

### Часть 2. Расширение
- ✅ Аутентификация (регистрация, вход, выход)
- ✅ Восстановление пароля (опционально)
- ✅ Статистика по текущему пользователю
- ✅ Роли и права доступа:
  - Пользователь — управляет своими рассылками
  - Менеджер — просматривает и управляет всеми рассылками
- ✅ Кеширование страниц через Redis

## Технологии
- Python 3.12+
- Django 5.x
- PostgreSQL
- Redis (кеширование)
- Bootstrap 5
- django-redis

## 📦 Установка и запуск
1. Клонировать репозиторий:
```
git clone https://github.com/bezza8418/mailing_service_project_4.git
cd mailing_service_project_4
```
2. Создать и активировать виртуальное окружение:
```
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```
3. Установить зависимости: 
```
`pip install -r requirements.txt`
```
4. Настроить переменные окружения:
```
Создай файл .env в корне проекта:

DB_NAME=mailing_service_db
DB_USER=postgres
DB_PASSWORD=твой_пароль
DB_HOST=localhost
DB_PORT=5432
```
5. Создать базу данных PostgreSQL:
```
CREATE DATABASE mailing_service_db;
```
6. Применить миграции: 
```
`python manage.py migrate`
````
7. Создать суперпользователя:
```
python manage.py createsuperuser
```
8. Запустить Redis:
```
# Windows:
redis-server.exe --service-start
# Mac/Linux:
redis-server
```
9. Запустить сервер:
```
python manage.py runserver
```
10. Открыть в браузере:
```
http://127.0.0.1:8000/
```

## 📋 Доступные страницы
| Страница	   | URL  |
|-------------|:--|
| Главная     | /  |
| Клиенты     | /clients/  |
| Сообщения   | /messages/  |
| Рассылки    | /mailings/  |
| Вход        | /users/login/  |
| Регистрация | /users/register/  |
| Админка     | /admin/  |

## 👥 Роли и права
|Роль   |Возможности   |
|---|---|
|Пользователь   |Создание, редактирование, удаление своих рассылок и клиентов   |
|Менеджер   |Просмотр и управление всеми рассылками   |

## 🧪 Команды
|Команда   |Описание   |
|---|---|
|python manage.py start_mailing <id>   |Запустить рассылку по ID   |
|python manage.py create_groups   |Создать группу "Менеджеры"   |

## 📁 Структура проекта
```text
mailing_service_project_4/
├── config/                 # Настройки Django
│   ├── settings.py
│   └── urls.py
├── mailing/                # Приложение рассылок
│   ├── models.py           # Client, Message, Mailing, MailingAttempt
│   ├── views.py            # CRUD + статистика
│   ├── services.py         # Логика отправки
│   ├── admin.py            # Регистрация в админке
│   └── templates/          # Шаблоны
├── users/                  # Приложение аутентификации
│   ├── models.py           # Кастомная модель User
│   ├── views.py            # Регистрация, вход, выход
│   └── forms.py
├── .env                    # Переменные окружения (не коммитится)
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## 📄 Лицензия
Проект разработан в учебных целях.

## 📞 Контакты
Автор: bezza8418