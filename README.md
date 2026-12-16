# DjangoDRFHome

Проект подготовлен на Django с использованием PostgreSQL.

# Клонируем репозиторий
git clone https://github.com/oMakom/DjangoDRFHome.git

# Устанавливаем зависимости через Poetry
poetry install

# Настраиваем переменные окружения:
создайте .env в корне по образцу .env.example и пропишите SECRET_KEY и настройки БД

# Применяем миграции
py manage.py migrate

# Создаём суперпользователя
py manage.py createsuperuser

# Запускаем сервер разработки
py manage.py runserver

## Описание проекта

Бэкенд-сервер для LMS-системы (платформа онлайн-обучения) в формате SPA: сервер возвращает клиенту JSON-структуры. 
Реализованы CRUD-операции для курсов и уроков, кастомная модель пользователя с авторизацией по email. 
Работоспособность каждого эндпоинта проверена с помощью Postman.

## Приложение `users`

Создана модель `User` (кастомная, на базе AbstractUser):
- авторизация -> email (email указан в качестве USERNAME_FIELD)
- телефон -> phone_number
- город -> city
- аватарка -> avatar

Реализовано (дополнительное задание):
- эндпоинт для редактирования профиля любого пользователя на основе ViewSet (`UserViewSet`): 
  просмотр списка, профиля, создание, обновление (PATCH) и удаление

## Приложение `courses`

В приложении созданы модели `Course` и `Lesson`.

### Course
- название -> name
- превью (картинка) -> preview
- описание -> description

### Lesson
- название -> name
- описание -> description
- превью (картинка) -> preview
- ссылка на видео -> video_url

Реализовано:
- CRUD для курса на основе ViewSet (ModelViewSet модель Course): список, создание, получение, обновление и удаление
- CRUD для уроков на основе Generic-классов (модель Lesson): ListAPIView, CreateAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView
- простейшие сериализаторы для обеих моделей (ModelSerializer, fields = "__all__")
- маршрутизация: для ViewSet — роутер, для generic-вью — обычные пути

Эндпоинты API:
- `/course/` — CRUD курсов (ViewSet)
- `/course/lessons/` — список уроков
- `/course/lessons/create/` — создание урока
- `/course/lessons/<pk>/` — получение урока
- `/course/lessons/<pk>/update/` — обновление урока
- `/course/lessons/<pk>/delete/` — удаление урока
- `/users/` — список пользователей
- `/users/<pk>/` — профиль пользователя и его обновление (PATCH)

На данном этапе безопасность не реализована: объекты и модели не закрыты авторизацией.

Сформированы миграции для всех моделей.