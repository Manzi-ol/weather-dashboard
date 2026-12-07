# Weather Dashboard

> Terminal weather dashboard — current conditions + 5-step forecast using the **OpenWeatherMap free API**.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![API](https://img.shields.io/badge/OpenWeatherMap_API-orange?style=flat)

---

## Preview

```
========================================
  Kigali, RW
========================================
  Condition  : Partly Cloudy
  Temperature: 22.4°C  (feels like 21.0°C)
  Humidity   : 65%
  Wind Speed : 3.2 m/s
  Sunrise    : 06:01    Sunset: 18:12
========================================

  5-Step Forecast:
    Mon 20 Apr 12:00  —  22.4°C  Partly Cloudy
    Mon 20 Apr 15:00  —  24.1°C  Clear Sky
    Mon 20 Apr 18:00  —  20.8°C  Light Rain
    Mon 20 Apr 21:00  —  18.5°C  Overcast Clouds
    Tue 21 Apr 00:00  —  17.2°C  Mist
```

---

## Setup

1. Get a **free** API key at [openweathermap.org](https://openweathermap.org/api)
2. Clone & install:

```bash
git clone https://github.com/Manzi-ol/weather-dashboard
cd weather-dashboard
pip install -r requirements.txt
cp .env.example .env
# Add your API key to .env: OWM_API_KEY=your_key_here
```

---

## Usage

```bash
python weather.py --city "Kigali"
python weather.py --city "Nairobi" --forecast
python weather.py --city "London" --forecast
```

---

## Tech Stack

- **requests** — OpenWeatherMap API calls
- **python-dotenv** — API key management

---

*Part of [Manzi's 100 GitHub Projects Roadmap](https://github.com/Manzi-ol) · Project #17*

## Install

```bash
pip install manzi-weather-dashboard
weather-dashboard --help
```

Prebuilt wheels and sdists are attached to every GitHub Release. `publish.yml` ships the package to PyPI via Trusted Publishing (no API token).
