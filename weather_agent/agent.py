import datetime
from google.adk.agents import Agent

def get_current_time(city: str) -> dict:
    """
    Gets the current time for a given city.

    Args:
        city (str): The name of the city to get the time for. Supported cities: New York, London, Tokyo.

    Returns:
        dict: A dictionary containing the 'status' key ('success' or 'error').
              If success, contains a 'data' key with the mock current time string.
              If error, contains an 'error' key with the error details.
    """
    city_lower = city.lower()
    
    mock_times = {
        'new york': '10:00 AM EST',
        'london': '3:00 PM GMT',
        'tokyo': '12:00 AM JST (Next Day)'
    }
    
    if city_lower in mock_times:
        return {
            'status': 'success',
            'data': mock_times[city_lower]
        }
    else:
        return {
            'status': 'error',
            'error': f"Time data not available for city: {city}"
        }

def get_weather(city: str) -> dict:
    """
    Gets the current weather for a given city.

    Args:
        city (str): The name of the city to get the weather for. Supported cities: New York, London, Tokyo.

    Returns:
        dict: A dictionary containing the 'status' key ('success' or 'error').
              If success, contains a 'data' key with 'temperature' and 'condition' mock weather data.
              If error, contains an 'error' key with the error details.
    """
    city_lower = city.lower()
    
    mock_weather = {
        'new york': {'temperature': '72°F', 'condition': 'Sunny'},
        'london': {'temperature': '15°C', 'condition': 'Rainy'},
        'tokyo': {'temperature': '20°C', 'condition': 'Cloudy'}
    }
    
    if city_lower in mock_weather:
        return {
            'status': 'success',
            'data': mock_weather[city_lower]
        }
    else:
        return {
            'status': 'error',
            'error': f"Weather data not available for city: {city}"
        }

root_agent = Agent(
    model="gemini-1.5-flash-latest",
    name='weather_time_agent',
    description="An agent that provides the current time and weather for New York, London, and Tokyo.",
    instruction="You are a helpful agent. Use the provided tools to answer time and weather questions concisely.",
    tools=[get_current_time, get_weather]
)
