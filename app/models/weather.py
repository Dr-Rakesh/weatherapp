from pydantic import BaseModel
from typing import Optional

class WeatherDisplay(BaseModel):
    city: str
    country: str
    temp: float
    feels_like: float
    humidity: int
    wind_speed: float
    description: str
    weather_code: int
