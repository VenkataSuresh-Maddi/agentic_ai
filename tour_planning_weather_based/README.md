# Tour Planning Weather Agent

This script (`agent.py`) answers weather questions, looks up popular places in a city, and suggests activities based on the weather.

## Install libraries

```bash
pip install langchain langchain-google-genai langgraph requests python-dotenv
```

## API keys

Create a `.env` file in the project root and add these keys:

```env
GOOGLE_API_KEY=your_gemini_key
Weather=your_openweathermap_key
google_maps_api=your_google_places_key
```

- `GOOGLE_API_KEY`: Gemini API key from Google AI Studio
- `Weather`: OpenWeatherMap API key
- `google_maps_api`: Google Cloud key with Places API (New) enabled

## Run

```bash
python3 tour_planning_weather_based/agent.py
```

Type `exit` to stop.
