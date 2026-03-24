# 🎸 Темний Горизонт — Flask Music Band Website

Повноцінний сайт музичного гурту на Flask із темним rock-естетичним дизайном.

## Функціонал
- **Головна** — Hero-секція, останні альбоми, цитата гурту
- **Про проект** — склад гурту, стиль, концерти
- **Історія гурту** — хронологічний таймлайн
- **Альбоми** — список всіх релізів
- **Сторінка альбому** — обкладинка, опис, трек-лист
- **Адмін** — Додавання / редагування / видалення альбомів (після авторизації)

## Локальний запуск

```bash
pip install -r requirements.txt
python wsgi.py
```

Відкрийте http://localhost:5000  
Логін: `admin` / Пароль: `admin123`

---

## Деплой на Heroku

### 1. Встановіть Heroku CLI
https://devcenter.heroku.com/articles/heroku-cli

### 2. Ініціалізуйте git та задеплойте

```bash
cd band_site

git init
git add .
git commit -m "Initial commit"

heroku login
heroku create your-band-site-name

# Додайте PostgreSQL (безкоштовний план)
heroku addons:create heroku-postgresql:essential-0

# Встановіть секретний ключ
heroku config:set SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")

# Задеплойте
git push heroku main

# База ініціалізується автоматично через Procfile release step
heroku open
```

### 3. Зміна пароля адміна (рекомендовано)

```bash
heroku run python
>>> from app import app, db, User
>>> with app.app_context():
...     u = User.query.filter_by(username='admin').first()
...     u.set_password('ВАШ_НАДІЙНИЙ_ПАРОЛЬ')
...     db.session.commit()
```

---

## Структура проекту

```
band_site/
├── app.py              # Flask application, моделі, маршрути
├── wsgi.py             # WSGI entry point
├── init_db.py          # Ініціалізація БД (для Heroku release)
├── requirements.txt
├── Procfile
├── runtime.txt
├── templates/
│   ├── base.html       # Базовий шаблон з navbar/footer
│   ├── index.html      # Головна сторінка
│   ├── about.html      # Про проект
│   ├── history.html    # Історія гурту
│   ├── albums.html     # Список альбомів
│   ├── album_detail.html  # Сторінка альбому
│   ├── album_form.html    # Форма додавання/редагування
│   └── login.html      # Вхід
└── static/
    ├── css/style.css   # Стилі (dark rock aesthetic)
    └── js/main.js      # Анімації, інтерактивність
```
