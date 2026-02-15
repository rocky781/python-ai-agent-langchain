"""
Configuration settings for the AI agent
"""
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
    ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY")
    
    DEFAULT_MODEL = "gpt"
    TEMPERATURE = 0
    MAX_TOKENS = 1000
    
    TOOL_TIMEOUT = 30
    AGENT_MAX_ITERATIONS = 10
    
    MEMORY_TYPE = "buffer"
    MEMORY_KEY = "chat_history"
    
    VERBOSE = True
    
    @classmethod
    def get_llm_config(cls):
        return {
            "model": cls.DEFAULT_MODEL,
            "temperature": cls.TEMPERATURE,
            "max_tokens": cls.MAX_TOKENS
        }
    
    @classmethod
    def get_agent_config(cls):
        return {
            "max_iterations": cls.AGENT_MAX_ITERATIONS,
            "verbose": cls.VERBOSE
        }

config = Config()
