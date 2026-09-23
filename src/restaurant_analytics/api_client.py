import os
import requests
from dotenv import load_dotenv

load_dotenv()

class APIClient:
    """Fetch external data via APIs."""

    def __init__(self):
        self.openweathermap_key = os.getenv('OPENWEATHER_API_KEY', '')
        self.nutritionix_key = os.getenv('NUTRITIONIX_KEY', '')
        self.nutritionix_id = os.getenv('NUTRITIONIX_ID', '')

    def get_weather_data(self, city='New York', days=7):
        """Fetch weather data to correlate with sales."""
        if not self.openweathermap_key:
            print("⚠ No API key - using mock weather data")
            import random
            return {
                'temperatures': [random.randint(15, 35) for _ in range(days)],
                'conditions': ['Sunny', 'Cloudy', 'Rainy'] * (days // 3 + 1)
            }

        url = "http://api.openweathermap.org/data/2.5/forecast"
        params = {'q': city, 'appid': self.openweathermap_key, 'units': 'metric'}

        try:
            response = requests.get(url, params=params)
            data = response.json()
            temperatures = [item['main']['temp'] for item in data['list'][:days * 8]]
            conditions = [item['weather'][0]['main'] for item in data['list'][:days * 8]]
            return {'temperatures': temperatures, 'conditions': conditions}
        except Exception as e:
            print(f"Error fetching weather: {e}")
            return None

    def get_nutrition_info(self, food_item):
        """Get nutritional information for menu items."""
        if not self.nutritionix_key:
            return {'calories': 500, 'protein': 25, 'carbs': 45, 'fat': 20}

        url = "https://trackapi.nutritionix.com/v2/natural/nutrients"
        headers = {
            'x-app-id': self.nutritionix_id,
            'x-app-key': self.nutritionix_key,
            'Content-Type': 'application/json'
        }
        data = {'query': food_item}

        try:
            response = requests.post(url, json=data, headers=headers)
            result = response.json()
            return {
                'calories': result['foods'][0]['nf_calories'],
                'protein': result['foods'][0]['nf_protein'],
                'carbs': result['foods'][0]['nf_total_carbohydrate'],
                'fat': result['foods'][0]['nf_total_fat']
            }
        except Exception as e:
            print(f"Error fetching nutrition: {e}")
            return None