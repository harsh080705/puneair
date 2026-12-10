"""Day 1 Open-Meteo fetcher for Pune air quality and weather data."""

import json
from typing import Any

import requests

PUNE_LATITUDE = 18.5204
PUNE_LONGITUDE = 73.8567
PUNE_TIMEZONE = "Asia/Kolkata"

AIR_QUALITY_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
REQUEST_TIMEOUT_SECONDS = 15


def _get_json(url: str, params: dict[str, Any]) -> dict[str, Any]:
    """Perform a GET request and return the parsed JSON payload."""
    response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT_SECONDS)
    response.raise_for_status()
    return response.json()


def fetch_air_quality(
    latitude: float = PUNE_LATITUDE,
    longitude: float = PUNE_LONGITUDE,
    timezone: str = PUNE_TIMEZONE,
) -> dict[str, Any]:
    """Fetch hourly air quality data for the given coordinates from Open-Meteo."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "pm10,pm2_5,carbon_monoxide,nitrogen_dioxide,sulphur_dioxide,ozone,us_aqi,european_aqi",
        "timezone": timezone,
        "forecast_days": 1,
    }
    return _get_json(AIR_QUALITY_URL, params)


def fetch_weather(
    latitude: float = PUNE_LATITUDE,
    longitude: float = PUNE_LONGITUDE,
    timezone: str = PUNE_TIMEZONE,
) -> dict[str, Any]:
    """Fetch hourly weather data for the given coordinates from Open-Meteo."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m,precipitation",
        "timezone": timezone,
        "forecast_days": 1,
    }
    return _get_json(WEATHER_URL, params)


def fetch_pune_data() -> dict[str, Any]:
    """Fetch both air quality and weather JSON payloads for Pune."""
    return {
        "air_quality": fetch_air_quality(),
        "weather": fetch_weather(),
    }


if __name__ == "__main__":
    data = fetch_pune_data()
    print(json.dumps(data, indent=2))
