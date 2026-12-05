import httpx

class GeoService:
    @staticmethod
    async def get_coordinates(city: str):
        url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
        async with httpx.AsyncClient() as client:
            response = await client.get(url)
            data = response.json()
            
            if not data.get("results"):
                return None
            
            result = data["results"][0]
            return {
                "lat": result["latitude"],
                "lon": result["longitude"],
                "name": result["name"],
                "country": result.get("country", "")
            }
