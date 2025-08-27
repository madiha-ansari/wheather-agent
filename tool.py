# from agents import Agent, Runner, RunConfig, function_tool
# from main import config

# @function_tool
# def usd_to_pkr():
#     # This function would typically call an API or perform a calculation
#     # For demonstration, we will return a static value
#     return "1 USD = 280 PKR"

# agent = Agent(
#     name="General agent",
#     instructions="You are a helpful assistant. Your task is to help the user with their queries.",
#     tools=[usd_to_pkr],
#     # max_iterations=3,
# )

# result = Runner.run_sync(agent, "what is the USD to PKR?", run_config=config)

# print(result.final_output)



from agents import Agent, Runner, RunConfig, function_tool
from main import config
import os
from dotenv import load_dotenv
import requests

load_dotenv()
api_key = os.getenv("WEATHER_API_KEY")

@function_tool
def get_weather(city: str):
    if not api_key:
        return "Weather API key is not set. Please check your environment variables."
    
    try:
        response = requests.get(
            f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"
        )
        response.raise_for_status()
        data = response.json()
        temp = data['current']['temp_c']
        condition = data['current']['condition']['text']
        return f"The current weather in {city} is {temp}°C with {condition.lower()}."
    except Exception as e:
        return f"Failed to get weather for {city}: {str(e)}"

agent = Agent(
    name="General agent",
    instructions="You are a helpful assistant. Your task is to help the user with their queries.",
    tools=[get_weather],
)

result = Runner.run_sync(agent, "What is the weather in lahore today?", run_config=config)

print(result.final_output)
