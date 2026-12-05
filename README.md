# weatherapp 
🛠 Technical Architecture Components
1. Frontend (Presentation Layer)
Tailwind CSS: Used via CDN for rapid, responsive UI styling.
Jinja2: Server-side templating engine used to inject dynamic weather data into the HTML.
Glassmorphism UI: A modern design aesthetic using backdrop filters and semi-transparent layers.
2. Backend (Application Layer)
FastAPI: High-performance web framework for handling asynchronous requests.
Httpx: An asynchronous HTTP client used to fetch data from external APIs without blocking the main thread.
Pydantic: Used for data validation and settings management.
3. External Services (Data Layer)
Geocoding API: Converts strings (e.g., "London") into GPS coordinates.
Forecast API: Provides current meteorological data based on coordinates.
📂 Repository Structure
text
├── main.py              # Entry point & App initialization
├── app/
│   ├── api/             # Route handlers (Controllers)
│   ├── core/            # Logic (Weather code mappings)
│   ├── services/        # External API communication logic
│   ├── static/          # CSS and frontend assets
│   └── templates/       # HTML files (Jinja2)
└── requirements.txt     # Dependency list

.
├── main.py
├── requirements.txt
└── app/
    ├── __init__.py
    ├── config.py
    ├── api/
    │   └── routes.py
    ├── core/
    │   └── weather_codes.py
    ├── models/
    │   └── weather.py
    ├── services/
    │   ├── geo_service.py
    │   └── weather_service.py
    ├── static/
    │   └── css/
    │       └── style.css
    └── templates/
        └── index.html
