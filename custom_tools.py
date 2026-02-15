"""
Custom tools for the AI agent
Additional tools can be added here
"""
from langchain.tools import Tool
import requests
import json


def calculate(expression: str) -> str:
    """Evaluate a mathematical expression."""
    try:
        allowed_chars = set("0123456789+-*/.() ")
        if all(c in allowed_chars for c in expression):
            result = eval(expression)
            return str(result)
        return "Error: Invalid characters in expression"
    except Exception as e:
        return f"Error: {str(e)}"


def get_date() -> str:
    """Get today's date."""
    from datetime import datetime
    return datetime.now().strftime("%Y-%m-%d")


def get_day_of_week() -> str:
    """Get the current day of the week."""
    from datetime import datetime
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    return days[datetime.now().weekday()]


calc_tool = Tool.from_function(
    func=calculate,
    name="calculator",
    description="Evaluates mathematical expressions"
)

date_tool = Tool.from_function(
    func=get_date,
    name="date",
    description="Gets today's date"
)

dow_tool = Tool.from_function(
    func=get_day_of_week,
    name="day_of_week",
    description="Gets the current day of the week"
)

additional_tools = [calc_tool, date_tool, dow_tool]
