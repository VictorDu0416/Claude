from flask import Flask, render_template, request, jsonify
import requests
from datetime import datetime

app = Flask(__name__)

# Weather condition to emoji mapping
WEATHER_ICONS = {
    0: "☀️",      # Clear sky
    1: "🌤️",     # Mainly clear
    2: "⛅",      # Partly cloudy
    3: "☁️",      # Overcast
    45: "🌫️",    # Foggy
    48: "🌫️",    # Depositing rime fog
    51: "🌦️",    # Light drizzle
    53: "🌧️",    # Moderate drizzle
    55: "🌧️",    # Dense drizzle
    61: "🌧️",    # Slight rain
    63: "🌧️",    # Moderate rain
    65: "⛈️",    # Heavy rain
    71: "❄️",     # Slight snow
    73: "❄️",     # Moderate snow
    75: "❄️",     # Heavy snow
    77: "❄️",     # Snow grains
    80: "🌧️",    # Slight rain showers
    81: "⛈️",    # Moderate rain showers
    82: "⛈️",    # Violent rain showers
    85: "❄️",     # Slight snow showers
    86: "❄️",     # Heavy snow showers
    95: "⛈️",    # Thunderstorm
    96: "⛈️",    # Thunderstorm with slight hail
    99: "⛈️",    # Thunderstorm with heavy hail
}

WEATHER_DESCRIPTION = {
    0: "Clear Sky",
    1: "Mainly Clear",
    2: "Partly Cloudy",
    3: "Overcast",
    45: "Foggy",
    48: "Foggy",
    51: "Light Drizzle",
    53: "Drizzle",
    55: "Heavy Drizzle",
    61: "Rainy",
    63: "Moderate Rain",
    65: "Heavy Rain",
    71: "Snowy",
    73: "Moderate Snow",
    75: "Heavy Snow",
    77: "Snow Grains",
    80: "Rain Showers",
    81: "Moderate Rain Showers",
    82: "Violent Rain Showers",
    85: "Snow Showers",
    86: "Heavy Snow Showers",
    95: "Thunderstorm",
    96: "Thunderstorm with Hail",
    99: "Severe Thunderstorm",
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/weather', methods=['POST'])
def get_weather():
    try:
        city = request.json.get('city', '').strip()
        
        if not city:
            return jsonify({'error': 'Please enter a city name'}), 400
        
        # Geocode the city using Open-Meteo's geocoding API
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_params = {
            'name': city,
            'count': 1,
            'language': 'en',
            'format': 'json'
        }
        
        geo_response = requests.get(geo_url, params=geo_params, timeout=5)
        geo_data = geo_response.json()
        
        if not geo_data.get('results'):
            return jsonify({'error': f'City "{city}" not found'}), 404
        
        location = geo_data['results'][0]
        latitude = location['latitude']
        longitude = location['longitude']
        city_name = location['name']
        country = location.get('country', '')
        
        # Get weather data from Open-Meteo
        weather_url = "https://api.open-meteo.com/v1/forecast"
        weather_params = {
            'latitude': latitude,
            'longitude': longitude,
            'current': 'temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m',
            'temperature_unit': 'celsius',
            'wind_speed_unit': 'kmh',
            'timezone': 'auto'
        }
        
        weather_response = requests.get(weather_url, params=weather_params, timeout=5)
        weather_data = weather_response.json()
        
        current = weather_data['current']
        weather_code = current['weather_code']
        
        result = {
            'city': city_name,
            'country': country,
            'temperature': current['temperature_2m'],
            'humidity': current['relative_humidity_2m'],
            'wind_speed': current['wind_speed_10m'],
            'condition': WEATHER_DESCRIPTION.get(weather_code, 'Unknown'),
            'icon': WEATHER_ICONS.get(weather_code, '❓'),
            'latitude': latitude,
            'longitude': longitude
        }
        
        return jsonify(result)
    
    except requests.exceptions.Timeout:
        return jsonify({'error': 'Request timed out. Please try again.'}), 500
    except requests.exceptions.RequestException as e:
        return jsonify({'error': f'Error fetching weather data: {str(e)}'}), 500
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)