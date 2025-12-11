Разработано простое веб-приложение на Python (Flask), которое возвращает текущую температуру в указанном городе через API OpenWeatherMap. Приложение упаковано в Docker-контейнер и доступно по HTTP через порт 5000.
Клонировать или создать проект с файлами: app.py, Dockerfile, requirements.txt:
    pip install -r requirements.txt
Создайте файл .env с API_KEY из OpenWeatherMap    
Получить API-ключ на OpenWeatherMap.
Собрать Docker-образ:
    docker build -t weather-app .
Запустить контейнер:
    docker run -d -p 5000:5000 --env-file .env weather-app
 Проверить работу приложения:
    http://localhost:5000/weather/<city> 
           