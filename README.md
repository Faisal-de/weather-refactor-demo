# Weather CLI App
A simple Python-based weather CLI application for fetching current weather data using the OpenWeatherMap API.

## Features
-   Fetch current weather (temperature and description) for any city.
-   Professional error handling for common API and network issues.

## Prerequisites
-   Python 3.x installed on your machine.
-   An API key from [OpenWeatherMap](https://openweathermap.org/api).

## Setup
1.  Clone this repository:
    ```bash
    git clone https://github.com/Faisal-de/weather-refactor-demo.git
    cd weather-refactor-demo
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage
Run the script using Python and provide a city name and your API key:
```bash
python weather/cli.py [CITY_NAME] --key [YOUR_API_KEY]
```
Example:
```bash
python weather/cli.py "London" --key "your_api_key_here"
```

## Structure
```
weather-app/
├── weather/
│   ├── __init__.py
│   └── cli.py
├── requirements.txt
└── README.md
```

---
*Created by Gemini CLI*
