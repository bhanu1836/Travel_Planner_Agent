# AutoGen Travel Planner

A multi-agent system for intelligent trip planning using Microsoft AutoGen v0.4. This system utilizes cooperative AI agents with external tools to research destinations and create comprehensive, accurate travel itineraries.

## Features

- **Multi-Agent Collaboration**: Travel Planner and Researcher agents work together
- **AI-Powered Planning**: Uses DeepSeek Chat model via OpenRouter
- **Real-Time Data Integration**: Weather forecasts, flight prices, exchange rates, and place information
- **External Tool Support**: Web search, Google Places API, weather APIs, and flight search
- **Flexible Configuration**: Easy-to-modify settings and termination conditions
- **Extensible Architecture**: Modular design for adding new agents and tools

## Agents

- **Travel Planner Agent**: Creates detailed itineraries with real-time flight and accommodation data
- **Research Agent**: Conducts destination research using web search and location APIs

## External Tools

- **Weather API**: 7-day weather forecasts for destination planning
- **Google Places API**: Attractions, restaurants, and accommodation recommendations
- **Flight Search API**: Real-time flight prices and schedules via Amadeus
- **Exchange Rate API**: Current currency conversion rates for budgeting
- **Web Search**: Latest travel information and destination insights

## Prerequisites

- Python 3.8+
- API Keys:
  - OpenRouter API key for DeepSeek model access
  - OpenWeatherMap API key (optional)
  - Google Places API key (optional)
  - SerpAPI key for web search (optional)
  - Amadeus API credentials for flights (optional)

## Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "2.Travel Planner"
   ```

2. **Create and activate virtual environment**
   ```bash
   # Windows
   python -m venv .venv
   .venv\Scripts\activate
   
   # Mac/Linux
   python -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Create a `.env` file in the project root with:
   ```env
   # Required
   OPEN_ROUTER_API_KEY=your_openrouter_api_key_here
   
   # Optional - for enhanced functionality
   OPENWEATHER_API_KEY=your_openweather_key
   GOOGLE_PLACES_API_KEY=your_google_places_key
   SERPAPI_KEY=your_serpapi_key
   AMADEUS_CLIENT_ID=your_amadeus_client_id
   AMADEUS_CLIENT_SECRET=your_amadeus_client_secret
   ```

## Usage

### Basic Usage
```bash
python main.py
```

### Example: Planning a Trip
The system will create a 5-day Paris itinerary by default. To customize:

```python
from autogen_agentchat.messages import TextMessage
from teams.travel_team import team

# Customize your travel request
task = TextMessage(
    content="Plan a 7-day adventure trip to Tokyo with cultural experiences and budget under $2000",
    source="User"
)
```

### Tool Usage Examples
```python
# Weather forecast
from tools.weather_api import get_weather_forecast
weather = get_weather_forecast("Paris", days=7)

# Places of interest
from tools.places_api import get_places_info
attractions = get_places_info("Tokyo", "tourist_attraction")
restaurants = get_places_info("Tokyo", "restaurant")

# Exchange rates
from tools.exchange_rate import get_exchange_rates
rates = get_exchange_rates("USD", ["EUR", "JPY", "GBP"])

# Flight search
from tools.flight_api import search_flights
flights = search_flights("NYC", "PAR", "2025-06-15", "2025-06-22")
```

## Project Structure

```
2.Travel Planner/
├── main.py                 # Application entry point
├── README.md              # Project documentation
├── requirements.txt       # Dependencies
├── .env                   # Environment variables (create this)
├── agents/               # Agent definitions
│   ├── planner.py        # Travel planning agent with tools
│   └── researcher.py     # Research agent with web search
├── config/               # Configuration settings
│   └── settings.py       # API keys and model settings
├── models/               # AI model configurations
│   └── deepseekModel.py  # DeepSeek model client setup
├── teams/                # Team workflows
│   └── travel_team.py    # RoundRobin team configuration
├── tools/                # External API integrations
│   ├── web_search.py     # Web search functionality
│   ├── weather_api.py    # Weather forecasts
│   ├── places_api.py     # Google Places integration
│   ├── flight_api.py     # Flight search via Amadeus
│   └── exchange_rate.py  # Currency conversion
├── utils/                # Helper functions
│   └── utils.py          # State management and termination
└── tests/                # Unit tests
    └── agents_test.py    # Agent and tool testing
```

## Configuration

### Model Settings
Modify [`config/settings.py`](config/settings.py) to adjust:
- Model selection and parameters
- Maximum conversation turns
- Termination keywords
- API configurations and rate limits
- Tool availability settings

### Agent Customization
- **Travel Planner**: Edit [`agents/planner.py`](agents/planner.py) - Uses flight and places tools
- **Researcher**: Edit [`agents/researcher.py`](agents/researcher.py) - Uses weather, web search, and places tools

### Tool Configuration
Each tool in [`tools/`](tools/) can be configured independently:
- Enable/disable specific APIs
- Set rate limits and timeouts
- Configure data formats and filters

### Team Workflow
The [`teams/travel_team.py`](teams/travel_team.py) uses RoundRobin conversation flow. Agents take turns collaborating until the termination condition is met.

## API Key Setup

### Required APIs
1. **OpenRouter**: Get API key from [OpenRouter](https://openrouter.ai/)

### Optional APIs (for enhanced functionality)
2. **OpenWeatherMap**: Free tier available at [OpenWeatherMap](https://openweathermap.org/api)
3. **Google Places**: Get API key from [Google Cloud Console](https://console.cloud.google.com/)
4. **SerpAPI**: Web search API from [SerpAPI](https://serpapi.com/)
5. **Amadeus**: Flight data from [Amadeus for Developers](https://developers.amadeus.com/)

## Testing

Run the test suite:
```bash
python -m pytest tests/ -v
```

Test specific components:
```bash
# Test agents
python -m pytest tests/agents_test.py -v

# Test tools (requires API keys)
python tests/tools_test.py
```

## Tool Features

### Weather Integration
- 7-day forecasts for any destination
- Temperature, precipitation, and weather conditions
- Helps with packing recommendations and activity planning

### Places Discovery
- Tourist attractions with ratings and reviews
- Restaurant recommendations by cuisine type
- Hotel and accommodation options
- Local business information

### Flight Search
- Real-time flight prices and availability
- Multiple airline comparisons
- Round-trip and one-way options
- Direct integration with booking platforms

### Currency Exchange
- Real-time exchange rates
- Multi-currency support
- Budget planning assistance
- Historical rate trends

### Web Search
- Latest travel advisories and requirements
- Local events and festivals
- Transportation options
- Cultural insights and tips

## Extending the System

### Adding New Agents
1. Create a new agent file in [`agents/`](agents/)
2. Define tools and system message
3. Import and add to [`teams/travel_team.py`](teams/travel_team.py)
4. Update tests in [`tests/`](tests/)

### Adding New Tools
1. Create tool file in [`tools/`](tools/) directory
2. Implement function with proper error handling
3. Add API key to [`config/settings.py`](config/settings.py)
4. Import tool into relevant agents
5. Add configuration to `.env` file

### Custom Termination
Modify [`utils/utils.py`](utils/utils.py) to implement custom termination conditions based on:
- Tool usage results
- Data completeness
- User satisfaction metrics

## Dependencies

Key packages (see [`requirements.txt`](../requirements.txt)):
- `autogen-agentchat`: Core AutoGen framework
- `autogen-ext[openai]`: OpenAI model extensions
- `autogen-core`: AutoGen core functionality
- `dotenv`: Environment variable management
- `pydantic`: Data validation
- `requests`: HTTP client for API calls
- `tiktoken`: Token counting and management

## Troubleshooting

### Common Issues

1. **API Key Error**: 
   - Ensure all required API keys are set in `.env`
   - Check API key validity and quotas
   - Verify API endpoints are accessible

2. **Model Access**: 
   - Verify OpenRouter account has access to DeepSeek model
   - Check API credit balance

3. **Import Errors**: 
   - Check virtual environment activation
   - Verify all dependencies are installed
   - Ensure Python version compatibility

4. **Tool Failures**:
   - Check internet connectivity
   - Verify API service status
   - Review rate limiting and quotas
   - Enable tool error logging

### Debugging

Enable verbose logging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

Monitor tool usage and API calls in [`models/deepseekModel.py`](models/deepseekModel.py).

## Performance Tips

- **API Rate Limits**: Implement caching for frequently requested data
- **Tool Selection**: Disable unused tools to improve response time
- **Batch Requests**: Group similar API calls when possible
- **Fallback Options**: Implement graceful degradation when tools fail

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-tool`)
3. Add tests for new functionality
4. Ensure all tests pass
5. Update documentation
6. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For issues and questions:
- Check the [AutoGen documentation](https://microsoft.github.io/autogen/)
- Review the test files for usage examples
- Check API provider documentation for tool-specific issues
- Open an issue in the repository

## Changelog

### v1.1.0
- Added external tool integration
- Weather forecast support
- Places API integration
- Flight search capabilities
- Exchange rate lookup
- Web search functionality

### v1.0.0
- Initial release with basic agent collaboration
- DeepSeek model integration
- RoundRobin team workflow