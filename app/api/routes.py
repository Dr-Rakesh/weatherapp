from fastapi import APIRouter, Request, Form
from fastapi.templating import Jinja2Templates
from app.services.geo_service import GeoService
from app.services.weather_service import WeatherService

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/")
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@router.post("/weather")
async def get_weather_report(request: Request, city: str = Form(...)):
    geo_data = await GeoService.get_coordinates(city)
    
    if not geo_data:
        return templates.TemplateResponse("index.html", {
            "request": request, 
            "error": f"Could not find city: {city}"
        })

    weather = await WeatherService.get_weather(geo_data["lat"], geo_data["lon"])
    
    report = {
        "city": geo_data["name"],
        "country": geo_data["country"],
        **weather
    }
    
    return templates.TemplateResponse("index.html", {
        "request": request, 
        "weather": report
    })
