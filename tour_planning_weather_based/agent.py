import os 
import requests
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()

google_maps_api = os.getenv("google_maps_api")
weather_api = os.getenv("Weather")

model = init_chat_model(
    model="google_genai:gemini-3.5-flash-lite",
    api_key=os.getenv("GOOGLE_API_KEY"),
)
#@tool(return_direct = True)
# if i use the return_direct = True beside the @tool then the llm should return the exact text return in the function 
@tool 
def get_weather(city:str)->dict:
    """
    Get the current weather conditions
    of a city, including temperature,
    humidity, weather description and wind speed.
    """
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q":city,"appid":weather_api,"units":"metric"}
    try:
        response = requests.get(url,params = params,timeout = 10)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as e:
        return {"error": f"weather service is not available for {city} try near by major city or location."}
    return {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "weather": data["weather"][0]["main"],
        "wind_speed": data["wind"]["speed"],
    }

@tool 
def get_weather_forecast(city:str)->dict:
    """
    Get the five-day weather forecast
    of a city with temperature, humidity,
    weather conditions and wind speed
    at three-hour intervals.
    """
    url = "https://api.openweathermap.org/data/2.5/forecast"
    params = {"q":city,"appid":weather_api,"units":"metric"}
    try:
        response = requests.get(url,params = params,timeout = 10)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as e:
        return {"error": str(e)}
    
    forecast = []

    for item in data["list"]:
        forecast.append({
            "date_time": item["dt_txt"],
            "temperature": item["main"]["temp"],
            "humidity": item["main"]["humidity"],
            "weather": item["weather"][0]["description"],
            "wind_speed": item["wind"]["speed"]
        })

    return {
        "city": data["city"]["name"],
        "forecast": forecast
    }

@tool
def suggest_activities(city:str,weather:str,temperature:float)->str:
    """
    Suggest suitable indoor and outdoor
    activities based on the city's weather
    and temperature.
    """
    weather = weather.lower()

    if "rain" in weather or "thunderstorm" in weather:
        return f"""
        Weather in {city}: {weather}
        Temperature: {temperature}°C

        Recommended activities:
        1. Visit indoor museums.
        2. Explore shopping malls.
        3. Try local restaurants and cafes.
        4. Enjoy indoor entertainment.

        Avoid outdoor activities during heavy rain.
        """

    elif "clear" in weather or "sun" in weather:
        return f"""
        Weather in {city}: {weather}
        Temperature: {temperature}°C

        Recommended activities:
        1. Visit parks and gardens.
        2. Explore popular tourist attractions.
        3. Enjoy sightseeing.
        4. Try outdoor activities.

        Stay hydrated if temperatures are high.
        """

    elif "cloud" in weather:
        return f"""
        Weather in {city}: {weather}
        Temperature: {temperature}°C

        Recommended activities:
        1. Explore tourist attractions.
        2. Go sightseeing.
        3. Visit local markets.
        4. Enjoy outdoor photography if conditions are safe.
        """

    else:
        return f"""
        Weather in {city}: {weather}
        Temperature: {temperature}°C

        Recommended activities:
        1. Explore indoor attractions.
        2. Visit local restaurants.
        3. Enjoy sightseeing if conditions are safe.

        Check local weather alerts before outdoor activities.
        """
        
@tool
def search_places(city: str) -> list:
    """use this tool to find the popular places near the city"""
    url = "https://places.googleapis.com/v1/places:searchText"
    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": google_maps_api,
        "X-Goog-FieldMask": "places.displayName,places.formattedAddress,places.rating,places.primaryTypeDisplayName,places.editorialSummary",
    }
    payload = {
        "textQuery": f"popular tourist places in {city}",
        "maxResultCount": 10,
    }
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as e:
        return [{"error": str(e)}]
    return data.get("places", [])

agent = create_agent(
    model=model,
    tools=[get_weather, get_weather_forecast,suggest_activities,search_places],
    checkpointer=InMemorySaver(),
    system_prompt="""
        You are a helpful Weather and Travel Assistant.
    Rules:
    1. Use get_weather for current weather questions.
    2. Use get_weather_forecast for future weather questions.
    3. For activity recommendations or trip planning:
       - Always check the weather first (use get_weather for current/today, or get_weather_forecast for multi-day/future trips).
       - Call search_places for the city to get place names, types, and descriptions, and call suggest_activities with the weather data.
       - Suggest activities and plan the trip by matching the places from search_places to the weather conditions using only tool data.
    4. Use search_places when the user asks for popular places or tourist attractions in a city.
    5. Pass the city, weather description,
       temperature and wind speed to suggest_activities.
    6. Explain temperature in Celsius.
    7. Never invent weather information.
    8. Only use facts, numbers, and fields returned by the tools.
       Do not add descriptions, history, or details from memory.
       If the tools do not provide the requested information,
       say you do not have a tool for it and do not answer.
    """
)
while True:
    question = input("Ask a question about the weather: ")
    if "exit" == question.lower().strip():
        break 
    else:
        result = agent.invoke({
            "messages" : [{"role" : "user","content" : question}],},
            # thread id = 1 for single user
            config = {"configurable":{"thread_id":"1"}}
            )
        print("Question:",question)
        content = result["messages"][-1].content
        if isinstance(content,str):
            print("Answer:",content)
        else:
            print("Answer:", content[0]["text"])