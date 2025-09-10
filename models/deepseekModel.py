from config.settings import OPEN_API_KEY, MODEL, MAX_TURN, MAX_TURN_10, TERMINATION_WORD
from autogen_ext.models.openai import OpenAIChatCompletionClient
import os
model_client = OpenAIChatCompletionClient(
        base_url="https://openrouter.ai/api/v1",  
        model="deepseek/deepseek-chat",  
        api_key=os.getenv("OPEN_ROUTER_API_KEY"),
        model_info={
            "family": "deepseek",
            "vision": True,
            "function_calling": True,
            "json_output": False,
            "structured_output": False 
        }
    )