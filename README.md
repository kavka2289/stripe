Django + Stripe Payment System

Django проект с интеграцией Stripe для обработки платежей.


Создание виртуального окружения
```bash
python -m venv venv
```

Активация виртуального окружения

```bash
venv\Scripts\activate
```

Установка зависимостей
```bash
pip install -r requirements.txt
```


**Как получить ключи Stripe:**
1. Зарегистрируйтесь на stripe.com
2. Перейдите в Dashboard -Developers - API keys
3. Скопируйте Publishable key и Secret key

Применение миграций
```bash
python manage.py makemigrations
python manage.py migrate
```

Создание суперпользователя
```bash
python manage.py createsuperuser
```

Запуск сервера
```bash
python manage.py runserver
```

## Технологии

Django- веб-фреймворк
Stripe - платежная система
