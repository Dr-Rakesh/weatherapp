# 🌦️ WeatherSphere

A modern, lightweight weather dashboard built with FastAPI and Tailwind CSS. WeatherSphere provides real-time meteorological data and geocoding without requiring any API keys, making it the perfect "zero-config" weather utility.

Python
FastAPI
License

✨ Features
Zero Configuration: No API keys required. Works out of the box using the Open-Meteo public API.
Smart Geocoding: Search for any city worldwide; the app automatically resolves coordinates.
Real-time Data: Get current temperature, wind speed, weather conditions, and relative humidity.
Modern UI: Responsive "Glassmorphism" design built with Tailwind CSS.
Asynchronous: Built on FastAPI and httpx for high-performance, non-blocking API requests.
🚀 Quick Start
Prerequisites
Python 3.9 or higher
Installation
Clone the repository:

bash
git clone https://github.com/your-username/weather-app.git
cd weather-app

Create a virtual environment:

bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

Install dependencies:

bash
pip install -r requirements.txt

Run the application:

bash
python main.py

The application will be available at http://127.0.0.1:8000.

🛠️ Tech Stack
Backend: FastAPI
Frontend: Jinja2 Templates, Tailwind CSS
HTTP Client: HTTPX (Async)
Data Source: Open-Meteo API
📂 Project Structure
text
├── main.py              # Application entry point
├── app/
│   ├── api/             # API route definitions
│   ├── core/            # Business logic & weather code mappings
│   ├── services/        # External API integration (Geo & Weather)
│   ├── static/          # CSS and client-side assets
│   └── templates/       # Jinja2 HTML templates
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation

📝 Usage
Enter a city name (e.g., "London" or "Tokyo") in the search bar.
The backend fetches coordinates via the Geocoding API.
The app then retrieves the latest weather data for those coordinates.
View the current conditions displayed in the weather card.
🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

Fork the Project
Create your Feature Branch (git checkout -b feature/AmazingFeature)
Commit your Changes (git commit -m 'Add some AmazingFeature')
Push to the Branch (git push origin feature/AmazingFeature)
Open a Pull Request
📄 License
Distributed under the MIT License. See LICENSE for more information.
