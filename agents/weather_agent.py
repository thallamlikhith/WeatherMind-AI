from phi.agent import Agent
from phi.model.groq import Groq
from tools.weather_tool import fetch_weather

weather_agent = Agent(
    name="Weather Agent",
    role="Fetch real-time weather data for a city",
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[fetch_weather],
    instructions=[
        "Call the weather tool with the city name.",
        "Return raw weather data only."
    ],
)
