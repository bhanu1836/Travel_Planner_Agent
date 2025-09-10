import requests
from typing import Dict, List
import json
import os

def web_search_tool(query: str, num_results: int = 5) -> str:
    """
    Search the web for travel-related information using SerpAPI or similar service.
    
    Args:
        query: Search query string
        num_results: Number of results to return
        
    Returns:
        Formatted search results as string
    """
    # Note: You'll need to get an API key from SerpAPI
    try:
        url = "https://serpapi.com/search"
        params = {
            "q": query,
            "api_key": os.getenv("SERPAPI_KEY"),
            "num": num_results,
            "engine": "google"
        }
        
        response = requests.get(url, params=params)
        data = response.json()
        
        results = []
        for result in data.get("organic_results", []):
            results.append(f"Title: {result.get('title')}\nURL: {result.get('link')}\nSnippet: {result.get('snippet')}\n")
        
        return "\n".join(results)
    except Exception as e:
        return f"Search failed: {str(e)}"