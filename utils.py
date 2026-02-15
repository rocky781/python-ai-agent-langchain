"""
Utilities for the AI agent
"""
import json
import logging
from datetime import datetime
from typing import Any, Dict

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def log_request(query: str, response: str):
    """Log agent requests and responses"""
    logger.info(f"[{datetime.now()}] Query: {query}")
    logger.info(f"[{datetime.now()}] Response: {response}")

def save_conversation(messages: list, filename: str = "conversation.json"):
    """Save conversation history to file"""
    with open(filename, "w") as f:
        json.dump(messages, f, indent=2)

def load_conversation(filename: str = "conversation.json") -> list:
    """Load conversation history from file"""
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def format_response(response: Any) -> str:
    """Format response for display"""
    if isinstance(response, dict):
        return json.dumps(response, indent=2)
    return str(response)

def validate_api_keys() -> bool:
    """Validate that required API keys are set"""
    import os
    from dotenv import load_dotenv
    load_dotenv()
    
    openai_key = os.environ.get("OPENAI_API_KEY")
    anthropic_key = os.environ.get("ANTHROPIC_API_KEY")
    
    return bool(openai_key or anthropic_key)

class AgentLogger:
    def __init__(self, log_file: str = "agent.log"):
        self.log_file = log_file
    
    def log(self, message: str, level: str = "INFO"):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_message = f"[{timestamp}] [{level}] {message}\n"
        
        with open(self.log_file, "a") as f:
            f.write(log_message)
        
        if level == "ERROR":
            logger.error(message)
        else:
            logger.info(message)

agent_logger = AgentLogger()
