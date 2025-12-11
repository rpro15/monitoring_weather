import os
from flask import Flask, jsonify
import requests

app = Flask(__name__)


API_KEY = os.getenv("API_KEY", "ваш_ключ_OpenWeatherMap")
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

@app.route('/weather/<city>')
def get_weather(city):
    params = {
        'q': city,
        'appid': API_KEY,
        'units': 'metric'
    }
    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        data = response.json()
        temperature = data['main']['temp']
        return jsonify({
            'city': city,
            'temperature': temperature,
            'unit': 'Celsius'
        })
    else:
        return jsonify({'error': 'City not found or API error'}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)