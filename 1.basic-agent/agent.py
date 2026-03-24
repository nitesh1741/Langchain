from langchain.agents import create_agent
from dotenv import load_dotenv
import os

load_dotenv()

def get_weather(city: str)-> str:
    """Get the current weather for a given city."""
    # In a real implementation, this function would call a weather API.
    # For this example, we'll just return a dummy weather report.
    return f"The current weather in {city} is sunny with a temperature of 25°C."


agent = create_agent(
    model="claude-sonnet-4-6",
    tools=[get_weather],
    system_prompt="You are a helpful assistant that provides weather information when asked."
)


def basic_agent():
    print("Hello from 1-basic-agent!")
    # Running the basic agent
    res = agent.invoke(
    {
        "messages":[
            {"role": "user", "content": "What is the weather in New York?"}
        ]
    }
    )
    print(res)