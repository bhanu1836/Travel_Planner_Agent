import requests
import json

def get_places_info(location: str, place_type: str = "tourist_attraction") -> str:
    """
    Get places of interest using Google Places API.
    
    Args:
        location: City or location name
        place_type: Type of places (restaurant, tourist_attraction, lodging, etc.)
        
    Returns:
        List of places with details
    """
    try:
        # First get coordinates
        geocode_url = "https://maps.googleapis.com/maps/api/geocode/json"
        geocode_params = {
            "address": location,
            "key": "YOUR_GOOGLE_PLACES_API_KEY"  # Add to .env
        }
        
        geo_response = requests.get(geocode_url, params=geocode_params)
        geo_data = geo_response.json()
        
        if not geo_data["results"]:
            return f"Location '{location}' not found"
        
        lat = geo_data["results"][0]["geometry"]["location"]["lat"]
        lng = geo_data["results"][0]["geometry"]["location"]["lng"]
        
        # Search for places
        places_url = "https://maps.googleapis.com/maps/api/place/nearbysearch/json"
        places_params = {
            "location": f"{lat},{lng}",
            "radius": 10000,  # 10km radius
            "type": place_type,
            "key": "YOUR_GOOGLE_PLACES_API_KEY"
        }
        
        places_response = requests.get(places_url, params=places_params)
        places_data = places_response.json()
        
        results = f"Top {place_type.replace('_', ' ')}s in {location}:\n"
        
        for place in places_data["results"][:10]:  # Top 10 results
            name = place.get("name", "Unknown")
            rating = place.get("rating", "No rating")
            price_level = "€" * place.get("price_level", 0) if place.get("price_level") else "Price not available"
            
            results += f"• {name} - Rating: {rating}/5, Price: {price_level}\n"
        
        return results
        
    except Exception as e:
        return f"Places lookup failed: {str(e)}"