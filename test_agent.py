"""
Testing module for AI agent
"""
import pytest
from main import get_llm, get_response
from tools import tools
import os
from dotenv import load_dotenv

load_dotenv()

def test_llm_connection():
    """Test if LLM connection works"""
    llm = get_llm("gpt")
    response = get_response(llm, "Hello, are you working?")
    assert response is not None
    assert len(response) > 0

def test_tools_available():
    """Test if tools are available"""
    assert len(tools) > 0
    tool_names = [tool.name for tool in tools]
    assert "add" in tool_names
    assert "subtract" in tool_names

def test_calculator_tool():
    """Test calculator tool"""
    calc_tool = next(t for t in tools if t.name == "add")
    result = calc_tool.func(2, 3)
    assert result == 5

def test_time_tool():
    """Test time tool"""
    time_tool = next(t for t in tools if t.name == "get_time")
    result = time_tool.func()
    assert result is not None
    assert ":" in result

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
