from autogen_agentchat.agents import AssistantAgent
from models.deepseekModel import model_client
from tools.flight_api import search_flights
from tools.places_api import get_places_info

travel_planner = AssistantAgent(
    name="Travel_Planner",
    model_client=model_client,
    description="An AI agent specialized in creating detailed travel itineraries",
    system_message="""
    You are a professional travel planner. Create detailed, practical itineraries 
    using real-time data from available tools:
    
    Available tools:
    - search_flights(origin, destination, departure_date, return_date): Find flights
    - get_places_info(location, place_type): Get attractions, restaurants, hotels
    
    Use the research agent's findings to create realistic, well-timed itineraries 
    that consider weather, local attractions, and practical travel constraints.
    """,
    tools=[search_flights, get_places_info]
)