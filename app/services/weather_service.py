import httpx
from app.core.weather_codes import get_weather_description

class WeatherService:
    @staticmethod
    async def get_weather(lat: float, lon: float):
        url = (
            f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
            "&current=temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m"
        )
        async with httpx.AsyncClient() as client:
            response = await client.get(url)
            data = response.json()["current"]
            
            return {
                "temp": data["temperature_2m"],
                "feels_like": data["apparent_temperature"],
                "humidity": data["relative_humidity_2m"],
                "wind_speed": data["wind_speed_10m"],
                "weather_code": data["weather_code"],
                "description": get_weather_description(data["weather_code"])
            }
