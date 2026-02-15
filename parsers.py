"""
Output parsers for agent responses
"""
from langchain.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import Optional

class MathResult(BaseModel):
    operation: str = Field(description="The math operation performed")
    operands: list = Field(description="The numbers used")
    result: float = Field(description="The result of the calculation")

class SearchResult(BaseModel):
    query: str = Field(description="The search query")
    results: list = Field(description="Search results")
    source: str = Field(description="Source of the search")

class WeatherInfo(BaseModel):
    city: str = Field(description="City name")
    temperature: str = Field(description="Temperature")
    conditions: str = Field(description="Weather conditions")

class AgentResponse(BaseModel):
    thought: str = Field(description="Agent's reasoning")
    action: str = Field(description="Action taken")
    result: str = Field(description="Result of the action")

math_parser = PydanticOutputParser(pydantic_object=MathResult)
search_parser = PydanticOutputParser(pydantic_object=SearchResult)
weather_parser = PydanticOutputParser(pydantic_object=WeatherInfo)
agent_parser = PydanticOutputParser(pydantic_object=AgentResponse)

parsers = {
    "math": math_parser,
    "search": search_parser,
    "weather": weather_parser,
    "agent": agent_parser
}

def get_parser(parser_type: str):
    return parsers.get(parser_type)
