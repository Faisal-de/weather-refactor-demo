import argparse
import requests
import sys

def get_weather(city, api_key):
    """Fetch weather data from OpenWeatherMap API."""
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        temp = data['main']['temp']
        description = data['weather'][0]['description']
        print(f"Weather in {city}: {temp}°C, {description.capitalize()}")
    except requests.exceptions.HTTPError as errh:
        print(f"Http Error: {errh}")
    except requests.exceptions.ConnectionError as errc:
        print(f"Error Connecting: {errc}")
    except requests.exceptions.Timeout as errt:
        print(f"Timeout Error: {errt}")
    except requests.exceptions.RequestException as err:
        print(f"Oops: Something Else {err}")
    except KeyError:
        print(f"City '{city}' not found.")

def main():
    parser = argparse.ArgumentParser(description="A simple Python Weather CLI app.")
    parser.add_argument("city", help="The name of the city to get weather for.")
    parser.add_argument("--key", help="Your OpenWeatherMap API key.", required=True)
    
    args = parser.parse_args()
    get_weather(args.city, args.key)

if __name__ == "__main__":
    main()
