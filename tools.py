from langchain.tools import Tool
from pydantic import BaseModel
from datetime import datetime
import requests


def add_numbers(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b


def subtract_numbers(a: int, b: int) -> int:
    """Subtract b from a."""
    return a - b


def multiply_numbers(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


def divide_numbers(a: int, b: int) -> float:
    """Divide a by b."""
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b


def get_current_time() -> str:
    """Get the current time."""
    now = datetime.now()
    return now.strftime("%Y-%m-%d %H:%M:%S")


def get_weather(city: str = "New York") -> str:
    """Get weather for a city. Note: This is a mock function."""
    return f"The weather in {city} is sunny and 72°F"


def search_wikipedia(query: str) -> str:
    """Search Wikipedia for information."""
    return f"Results for '{query}': Wikipedia search would return relevant articles."


def add(a: int, b: int) -> int:
    return a + b

def subtract(a: int, b: int) -> int:
    return a - b

def multiply(a: int, b: int) -> int:
    return a * b

def divide(a: int, b: int) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


tools = [
    Tool.from_function(
        func=add,
        name="add",
        description="Adds two integers together"
    ),
    Tool.from_function(
        func=subtract,
        name="subtract",
        description="Subtracts two integers"
    ),
    Tool.from_function(
        func=multiply,
        name="multiply",
        description="Multiplies two integers"
    ),
    Tool.from_function(
        func=divide,
        name="divide",
        description="Divides two numbers"
    ),
    Tool.from_function(
        func=get_current_time,
        name="get_time",
        description="Gets the current time"
    ),
    Tool.from_function(
        func=get_weather,
        name="get_weather",
        description="Gets weather for a city"
    ),
    Tool.from_function(
        func=search_wikipedia,
        name="wikipedia",
        description="Searches Wikipedia"
    ),
]
