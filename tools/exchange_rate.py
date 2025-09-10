import requests

def get_exchange_rates(base_currency: str = "USD", target_currencies: list = None) -> str:
    """
    Get current exchange rates for travel budgeting.
    
    Args:
        base_currency: Base currency code (e.g., 'USD')
        target_currencies: List of target currency codes
        
    Returns:
        Exchange rate information
    """
    if target_currencies is None:
        target_currencies = ["EUR", "GBP", "JPY", "CAD", "AUD"]
    
    try:
        url = f"https://api.exchangerate-api.com/v4/latest/{base_currency}"
        response = requests.get(url)
        data = response.json()
        
        results = f"Exchange rates (1 {base_currency} =):\n"
        
        for currency in target_currencies:
            if currency in data["rates"]:
                rate = data["rates"][currency]
                results += f"• {currency}: {rate:.4f}\n"
        
        results += f"\nLast updated: {data['date']}"
        return results
        
    except Exception as e:
        return f"Exchange rate lookup failed: {str(e)}"