"""
weather.py — Terminal weather dashboard using OpenWeatherMap free API.

Setup:
    1. Get a free API key at https://openweathermap.org/api
    2. cp .env.example .env  and fill in OWM_API_KEY
    3. pip install -r requirements.txt
    4. python weather.py --city "Kigali"
"""

import argparse
import os
from datetime import datetime

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OWM_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5"


def get_current_weather(city: str) -> dict:
    resp = requests.get(
        f"{BASE_URL}/weather",
        params={"q": city, "appid": API_KEY, "units": "metric"},
        timeout=10,
    )
    resp.raise_for_status()
    return resp.json()


def get_forecast(city: str) -> dict:
    resp = requests.get(
        f"{BASE_URL}/forecast",
        params={"q": city, "appid": API_KEY, "units": "metric", "cnt": 5},
        timeout=10,
    )
    resp.raise_for_status()
    return resp.json()


def display_current(data: dict):
    name = data["name"]
    country = data["sys"]["country"]
    temp = data["main"]["temp"]
    feels = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    desc = data["weather"][0]["description"].title()
    wind = data["wind"]["speed"]
    sunrise = datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%H:%M")
    sunset = datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%H:%M")

    print(f"\n{'='*40}")
    print(f"  {name}, {country}")
    print(f"{'='*40}")
    print(f"  Condition  : {desc}")
    print(f"  Temperature: {temp:.1f}°C  (feels like {feels:.1f}°C)")
    print(f"  Humidity   : {humidity}%")
    print(f"  Wind Speed : {wind} m/s")
    print(f"  Sunrise    : {sunrise}    Sunset: {sunset}")
    print(f"{'='*40}")


def display_forecast(data: dict):
    print("\n  5-Step Forecast:")
    for item in data["list"]:
        dt = datetime.fromtimestamp(item["dt"]).strftime("%a %d %b %H:%M")
        temp = item["main"]["temp"]
        desc = item["weather"][0]["description"].title()
        print(f"    {dt}  —  {temp:.1f}°C  {desc}")
    print()


def main():
    parser = argparse.ArgumentParser(description="Terminal Weather Dashboard")
    parser.add_argument("--city", required=True, help="City name, e.g. 'Kigali'")
    parser.add_argument("--forecast", action="store_true", help="Show 5-step forecast")
    args = parser.parse_args()

    if not API_KEY:
        print("Error: OWM_API_KEY not set. Check your .env file.")
        return

    current = get_current_weather(args.city)
    display_current(current)

    if args.forecast:
        forecast = get_forecast(args.city)
        display_forecast(forecast)


if __name__ == "__main__":
    main()
