# My Python App

> Демонстрационное Flask-приложение с веб-интерфейсом, JSON API и деплоем на PythonAnywhere.

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Flask](https://img.shields.io/badge/Flask-2.3-lightgrey)
![License](https://img.shields.io/badge/License-MIT-green)

## Проблема
Нужен минимальный, но правильно организованный пример веб-приложения на Python,
который показывает три навыка: роутинг, работу с шаблонами/статикой и деплой в облако.

## Решение
Flask-приложение с разделением на `templates/` и `static/`:
- HTML-страницы через `render_template` (наследование через `base.html`)
- JSON API на `/info`
- health-check на `/health`
- кастомная страница 404
- деплой на PythonAnywhere через gunicorn

## Скриншоты
![Главная](static/screenshots/main.png)
![Функции](static/screenshots/features.png)

## Локальный запуск

git clone https://github.com/Tkaheva/my-python-app.git
cd my-python-app
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
export FLASK_DEBUG=true          # Windows: set FLASK_DEBUG=true
python app.py
Откройте http://localhost:5000
## Деплой (PythonAnywhere)
Создайте виртуальное окружение и pip install -r requirements.txt
В разделе Web → WSGI configuration подключите app.py
Настройте gunicorn как WSGI-сервер
Задайте env-переменные STUDENT_NAME, STUDENT_GROUP
## Проверка
curl http://localhost:5000/info
curl http://localhost:5000/health
