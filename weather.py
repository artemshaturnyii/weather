import requests
import json

# Config
API_KEY = "34695c8c4421c066396e50649ba0f57b"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather_data(city_name):
    """
    Getting data about the weather in the city
    """
    # Request data
    params = {
        'q': city_name,
        'appid': API_KEY,
        'units': 'metric' ,
        'lang': 'en'
    }
    
    try:
        # Send GET request
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        
        # Retun json
        return response.json()
        
    except requests.exceptions.RequestException as e:
        print(f"Error during request: {e}")
        return None
    except json.JSONDecodeError as e:
        print(f"Error of decoding JSON: {e}")
        return None

def display_weather(data):
    """
    Show the weather data
    """
    if data is None:
        print("NO DATA")
        return
    
    # Getting data
    city = data['name']
    country = data['sys']['country']
    temp = data['main']['temp']
    feels_like = data['main']['feels_like']
    humidity = data['main']['humidity']
    pressure = data['main']['pressure']
    description = data['weather'][0]['description']
    wind_speed = data['wind']['speed'] if 'wind' in data else 0
    
    # Showing data
    print("=" * 40)
    print(f"Weather in {city}, {country}")
    print("=" * 40)
    print(f"Temperature: {temp}°C (feels like {feels_like}°C)")
    print(f"Description: {description.title()}")
    print(f"Humidity: {humidity}%")
    print(f"Pressure: {pressure} gPa")
    print(f"Wind speed: {wind_speed} m/c")
    print("=" * 40)

def main():
    while True:
        # Asking for the city name
        city_name = input("Print city name (or 'quit/exit' to exit): ").strip()

        if (city_name.lower() == 'quit') or (city_name.lower() == 'exit'):
            print("Goodbye!")
            break

        if not city_name:
            print("City name can't be empty!")
            continue

        # Getting data
        print(f"Getting data about the weather in {city_name}...")
        weather_data = get_weather_data(city_name)

        # Showing results
        display_weather(weather_data)
        print()

if __name__ == "__main__":
    main()

