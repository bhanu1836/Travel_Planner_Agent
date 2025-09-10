from autogen_agentchat.agents import AssistantAgent
from models.deepseekModel import model_client
from tools.web_search import web_search_tool
from tools.weather_api import get_weather_forecast
from tools.places_api import get_places_info
from tools.exchange_rate import get_exchange_rates

research_agent = AssistantAgent(
    name="Research_Agent",
    model_client=model_client,
    description="An AI agent specialized in travel research and destination analysis",
    system_message="""
    You are a travel research specialist. Use the available tools to gather accurate, 
    up-to-date information about destinations including:
    - Weather forecasts
    - Popular attractions and restaurants
    - Current exchange rates
    - Travel conditions and requirements
    
    Available tools:
    - web_search_tool(query): Search the web for travel information
    - get_weather_forecast(city, days): Get weather forecast
    - get_places_info(location, place_type): Find places of interest
    - get_exchange_rates(base_currency, target_currencies): Get currency rates
    
    Always use tools to verify information and provide accurate, current data.
    """,
    tools=[web_search_tool, get_weather_forecast, get_places_info, get_exchange_rates]
)