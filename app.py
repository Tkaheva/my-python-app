from flask import Flask, render_template
import datetime

app = Flask(__name__)

@app.route('/')
def hello_world():
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Мое улучшенное приложение</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }}
            .container {{ max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
            h1 {{ color: #2c3e50; text-align: center; }}
            .info {{ background: #e8f4fd; padding: 20px; border-radius: 5px; margin: 20px 0; }}
            .feature {{ background: #e8f6ef; padding: 15px; margin: 10px 0; border-radius: 5px; }}
            .nav {{ text-align: center; margin: 20px 0; }}
            .nav a {{ margin: 0 10px; text-decoration: none; color: #3498db; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 Мое улучшенное приложение v2.0</h1>
            
            <div class="nav">
                <a href="/">Главная</a>
                <a href="/info">Информация</a>
                <a href="/features">Функции</a>
            </div>
            
            <div class="info">
                <h2>О приложении</h2>
                <p><strong>Статус:</strong> ✅ Успешно работает на PythonAnywhere</p>
                <p><strong>Обновление:</strong> Внесены изменения в дизайн и функционал</p>
                <p><strong>Студент:</strong> Ваше имя</p>
                <p><strong>Группа:</strong> Ваша группа</p>
            </div>
            
            <p><strong>Время на сервере:</strong> {current_time}</p>
        </div>
    </body>
    </html>
    '''

@app.route('/info')
def info():
    return {
        "application": "My Python App",
        "version": "2.0",
        "status": "running",
        "framework": "Flask",
        "deployment": "PythonAnywhere",
        "features": ["Web interface", "JSON API", "Auto-reload"]
    }

@app.route('/features')
def features():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Функции приложения</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            .container { max-width: 800px; margin: 0 auto; }
            .feature { background: #e8f6ef; padding: 15px; margin: 10px 0; border-radius: 5px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🎯 Функции приложения</h1>
            <div class="feature">
                <h3>📊 Главная страница</h3>
                <p>Красиво оформленная главная страница с информацией о приложении</p>
            </div>
            <div class="feature">
                <h3>🔧 JSON API</h3>
                <p>API endpoint для получения информации в формате JSON</p>
            </div>
            <div class="feature">
                <h3>⚡ Автоматическое обновление</h3>
                <p>Приложение автоматически перезагружается при изменениях</p>
            </div>
            <a href="/">← Назад на главную</a>
        </div>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(debug=True)
