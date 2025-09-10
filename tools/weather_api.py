import requests
from datetime import datetime, timedelta
import json

def get_weather_forecast(city: str, days: int = 7) -> str:
    """
    Get weather forecast for a destination using OpenWeatherMap API.
    
    Args:
        city: City name
        days: Number of forecast days
        
    Returns:
        Weather forecast information
    """
    try:
        # Get coordinates first
        geo_url = f"http://api.openweathermap.org/geo/1.0/direct"
        geo_params = {
            "q": city,
            "limit": 1,
            "appid": "YOUR_OPENWEATHER_API_KEY"  # Add to .env
        }
        
        geo_response = requests.get(geo_url, params=geo_params)
        geo_data = geo_response.json()
        
        if not geo_data:
            return f"City '{city}' not found"
        
        lat, lon = geo_data[0]["lat"], geo_data[0]["lon"]
        
        # Get weather forecast
        weather_url = "http://api.openweathermap.org/data/2.5/forecast"
        weather_params = {
            "lat": lat,
            "lon": lon,
            "appid": "YOUR_OPENWEATHER_API_KEY",
            "units": "metric",
            "cnt": days * 8  # 8 forecasts per day (3-hour intervals)
        }
        
        weather_response = requests.get(weather_url, params=weather_params)
        weather_data = weather_response.json()
        
        forecast_summary = f"Weather forecast for {city}:\n"
        
        # Group by day and get daily summary
        daily_forecasts = {}
        for item in weather_data["list"][:days*8]:
            date = item["dt_txt"].split()[0]
            if date not in daily_forecasts:
                daily_forecasts[date] = []
            daily_forecasts[date].append(item)
        
        for date, forecasts in daily_forecasts.items():
            avg_temp = sum(f["main"]["temp"] for f in forecasts) / len(forecasts)
            weather_desc = forecasts[0]["weather"][0]["description"]
            forecast_summary += f"{date}: {avg_temp:.1f}°C, {weather_desc}\n"
        
        return forecast_summary
        
    except Exception as e:
        return f"Weather lookup failed: {str(e)}"