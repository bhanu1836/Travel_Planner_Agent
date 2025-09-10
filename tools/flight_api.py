import requests
from datetime import datetime

def search_flights(origin: str, destination: str, departure_date: str, return_date: str = None) -> str:
    """
    Search for flights using Amadeus API or similar service.
    
    Args:
        origin: Origin airport code (e.g., 'NYC')
        destination: Destination airport code (e.g., 'PAR')
        departure_date: Departure date in YYYY-MM-DD format
        return_date: Return date for round trip (optional)
        
    Returns:
        Flight search results
    """
    try:
        # Note: This is a simplified example. You'll need Amadeus API credentials
        url = "https://test.api.amadeus.com/v2/shopping/flight-offers"
        
        headers = {
            "Authorization": "Bearer YOUR_AMADEUS_ACCESS_TOKEN"  # Get via OAuth
        }
        
        params = {
            "originLocationCode": origin,
            "destinationLocationCode": destination,
            "departureDate": departure_date,
            "adults": 1
        }
        
        if return_date:
            params["returnDate"] = return_date
        
        response = requests.get(url, headers=headers, params=params)
        data = response.json()
        
        if "data" not in data:
            return "No flights found for the specified criteria"
        
        results = f"Flight options from {origin} to {destination}:\n"
        
        for offer in data["data"][:5]:  # Top 5 offers
            price = offer["price"]["total"]
            currency = offer["price"]["currency"]
            
            # Get first segment details
            segment = offer["itineraries"][0]["segments"][0]
            airline = segment["carrierCode"]
            departure = segment["departure"]["at"]
            arrival = segment["arrival"]["at"]
            
            results += f"• {airline}: {price} {currency}, Departs: {departure}, Arrives: {arrival}\n"
        
        return results
        
    except Exception as e:
        return f"Flight search failed: {str(e)}"